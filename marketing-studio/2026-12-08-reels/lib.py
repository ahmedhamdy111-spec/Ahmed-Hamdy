"""Shared helpers for the Arabian Estate reels (ffmpeg + PIL + Chrome headless). Python 3.12."""
import os, subprocess, shutil, sys, argparse
from PIL import Image, ImageFilter
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "_src")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
FPS = 30
FADE = 0.4

def run(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print(" ".join(cmd)); print(r.stderr[-2500:]); sys.exit(1)

def endcard(path):
    """Black end card: logo + WhatsApp number (Cairo)."""
    html = """<!doctype html><html lang=ar dir=rtl><head><meta charset=utf-8><style>
@font-face{font-family:C;src:url(Cairo-Bold.ttf);font-weight:700}
@font-face{font-family:C;src:url(Cairo-Black.ttf);font-weight:900}
*{margin:0;padding:0}body{width:1080px;height:1920px;background:#000;color:#fff;font-family:C;direction:rtl;overflow:hidden}
.n{direction:ltr;unicode-bidi:isolate;display:inline-block}</style></head><body>
<div style="position:absolute;top:640px;left:0;right:0;text-align:center">
<img src=logo-light.png style="width:560px">
<div style="font-size:92px;font-weight:900;margin-top:110px">واتساب</div>
<div style="font-size:118px;font-weight:900;margin-top:20px;color:#e40001"><span class=n>01000261129</span></div>
<div style="font-size:46px;opacity:.85;margin-top:60px">arabianestate.com</div></div></body></html>"""
    d = os.path.dirname(path)
    open(os.path.join(d, "endcard.html"), "w", encoding="utf-8").write(html)
    run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
         "--window-size=1080,1920", "--virtual-time-budget=3000", f"--screenshot={path}",
         "file:///" + os.path.join(d, "endcard.html").replace("\\", "/")])

def compose(photo, out, fgh=1000, fgy=120, grid=None):
    """1080x1920 frame: blurred copy as background, photo (centre-cropped to 1080xfgh) over it, dark gradients."""
    im = Image.open(os.path.join(SRC, photo + ".png")).convert("RGB")
    bg = im.copy(); s = max(1080 / bg.width, 1920 / bg.height)
    bg = bg.resize((int(bg.width * s) + 1, int(bg.height * s) + 1))
    l = (bg.width - 1080) // 2; t = (bg.height - 1920) // 2
    bg = bg.crop((l, t, l + 1080, t + 1920)).filter(ImageFilter.GaussianBlur(28))
    bg = Image.eval(bg, lambda v: int(v * 0.7))
    s = fgh / im.height; fg = im.resize((int(im.width * s) + 1, fgh))
    if fg.width < 1080:  # narrow/portrait source: fit by width instead
        s = 1080 / im.width; fg = im.resize((1080, int(im.height * s)))
    l = max(0, (fg.width - 1080) // 2); fg = fg.crop((l, 0, l + 1080, fg.height))
    bg.paste(fg, (0, fgy))
    ov = Image.new("L", (1, 1920))
    px = ov.load()
    for y in range(1920):
        a = 0
        if y > 950: a = min(235, int((y - 950) / 520 * 235))
        if y < 360: a = max(a, int((360 - y) / 360 * 150))
        px[0, y] = a
    ov = ov.resize((1080, 1920))
    bg.paste(Image.new("RGB", (1080, 1920), (0, 0, 0)), (0, 0), ov)
    bg.save(out)

def grid_frame(photos, out):
    """2x2 tile frame (each tile 540x960 centre-crop), dimmed."""
    im = Image.new("RGB", (1080, 1920))
    for i, p in enumerate(photos):
        a = Image.open(os.path.join(SRC, p + ".png")).convert("RGB")
        s = 960 / a.height; a = a.resize((int(a.width * s) + 1, 960))
        l = (a.width - 540) // 2; a = a.crop((l, 0, l + 540, 960))
        im.paste(a, ((i % 2) * 540, (i // 2) * 960))
    im = Image.eval(im, lambda v: int(v * 0.55)); im.save(out)

def kb(png, out, dur, zin=True):
    n = int(dur * FPS)
    z = f"min(1+0.09*on/{n},1.09)" if zin else f"max(1.09-0.09*on/{n},1.0)"
    vf = (f"scale=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS},format=yuv420p")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", png, "-vf", vf, "-c:v", "libx264", "-crf", "18", "-frames:v", str(n), out])

def build_video(work, scenes, total, ass, logo_until, name):
    """scenes: list of (start_seconds, frame_png). Last scene is the end card. Returns paths (base, silent)."""
    os.chdir(work)
    ts = [s[0] for s in scenes] + [total]
    clips = []
    for i, (t0, png) in enumerate(scenes):
        L = ts[i + 1] - t0 + (FADE if i < len(scenes) - 1 else 0)
        c = f"kb_{i}.mp4"; kb(png, c, L, zin=(i % 2 == 0)); clips.append(c)
    inp = []
    for c in clips: inp += ["-i", c]
    fc = ""; prev = "[0:v]"
    for k in range(1, len(clips)):
        fc += f"{prev}[{k}:v]xfade=transition=fade:duration={FADE}:offset={ts[k]:.2f}[x{k}];"; prev = f"[x{k}]"
    fc += f"{prev}null[v]"
    run(["ffmpeg", "-y", "-loglevel", "error"] + inp + ["-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-t", str(total), "base.mp4"])
    base = os.path.abspath("base.mp4")
    open("cap.ass", "w", encoding="utf-8").write(ass)
    fcs = (f"[1:v]scale=230:-1[l];[0:v][l]overlay=W-w-50:80:enable='lt(t,{logo_until})',ass=cap.ass:fontsdir=.,format=yuv420p[v]")
    sil = os.path.abspath(f"{name}_silent.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", "base.mp4", "-i", "logo-light.png", "-filter_complex", fcs, "-map", "[v]", "-r", str(FPS),
         "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", sil])
    return base, sil

def mux_voice(sil, base, vo, music, nocap, out, total):
    """Mix voice (and optional quiet, auto-ducked music) with the video. Video stream is copied (no re-encode)."""
    video = base if nocap else sil
    a = f"[1:a]apad=whole_dur={total},atrim=0:{total},asetpts=N/SR/TB,aformat=sample_rates=44100:channel_layouts=stereo[vo]"
    if music:
        fc = (a + f";[2:a]volume=0.5,aloop=loop=-1:size=2e9,atrim=0:{total},afade=t=in:d=1,afade=t=out:st={total-1.5}:d=1.5,aformat=sample_rates=44100:channel_layouts=stereo[m];"
              "[vo]asplit[v1][v2];[m][v1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];"
              "[duck][v2]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        inputs = ["-i", video, "-i", vo, "-i", music]
    else:
        fc = a + ";[vo]loudnorm=I=-14:TP=-1.5:LRA=11[a]"; inputs = ["-i", video, "-i", vo]
    run(["ffmpeg", "-y", "-loglevel", "error"] + inputs + ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-t", str(total), "-movflags", "+faststart", out])

def cli():
    p = argparse.ArgumentParser(description="Build the silent captioned reel; add --vo to mix a voice-over (needs a prior silent build).")
    p.add_argument("--vo"); p.add_argument("--music"); p.add_argument("--nocap", action="store_true", help="voice version without burned captions")
    return p.parse_args()

ASS_HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,Cairo,100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,0,2,70,70,360,1
Style: Big,Cairo,140,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,7,0,2,70,70,360,1
Style: Mid,Cairo,140,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,7,0,5,70,70,0,1
Style: Top,Cairo,76,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,0,8,70,70,260,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
RED = r"{\c&H000100E4&}"; WHITE = r"{\c&H00FFFFFF&}"
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
def dlg(a, b, style, text, layer=0, extra=""):
    return f"Dialogue: {layer},{ts(a)},{ts(b)},{style},,0,0,0,,{{\\fad(250,250)}}{extra}{text}\n"

def prep(HERE):
    W = os.path.join(HERE, "work"); os.makedirs(W, exist_ok=True)
    for f in ["Cairo-Bold.ttf", "Cairo-Black.ttf", "Cairo-Regular.ttf", "logo-light.png"]:
        shutil.copy(os.path.join(ROOT, f), W)
    endcard(os.path.join(W, "endcard.png"))
    return W

def frames(W, photos):
    out = []
    for i, p in enumerate(photos):
        f = os.path.join(W, f"f_{i}.png")
        compose(p, f); out.append(f)
    return out

def finish(HERE, W, scenes, total, ass, logo_until, name, cover_t):
    args = cli()
    silp = os.path.join(HERE, f"{name}_silent.mp4"); basep = os.path.join(W, "base.mp4")
    if args.vo:
        assert os.path.exists(silp), "run build.py once without --vo first"
        mux_voice(silp, basep, os.path.abspath(args.vo), os.path.abspath(args.music) if args.music else None, args.nocap, os.path.join(HERE, f"{name}_vo.mp4"), total)
        print("wrote", f"{name}_vo.mp4"); return
    base, sil = build_video(W, scenes, total, ass, logo_until, name)
    shutil.move(sil, silp)
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", silp, "-ss", str(cover_t), "-frames:v", "1", os.path.join(HERE, f"{name}_cover.png")])
    print("built", silp)

# ---------- house style (Ahmed 2026-12-08): black background, photo in a band at the top, text on black under it ----------
HOUSE_PHOTO_TOP, HOUSE_PHOTO_MAXH, HOUSE_TEXT_Y = 300, 780, 1150

def house_frame(src_path, out):
    """1080x1920 black frame; the photo fills the width in a band at the top (centre-cropped to at most
    HOUSE_PHOTO_MAXH), with a thin red rule under it. Captions go on the black below (see house_pos)."""
    im = Image.open(src_path).convert("RGB")
    s = 1080 / im.width
    fg = im.resize((1080, int(im.height * s)), Image.LANCZOS)
    if fg.height > HOUSE_PHOTO_MAXH:
        t = (fg.height - HOUSE_PHOTO_MAXH) // 2; fg = fg.crop((0, t, 1080, t + HOUSE_PHOTO_MAXH))
    bg = Image.new("RGB", (1080, 1920), (0, 0, 0))
    bg.paste(fg, (0, HOUSE_PHOTO_TOP))
    bg.paste(Image.new("RGB", (1080, 8), (228, 1, 0)), (0, HOUSE_PHOTO_TOP + fg.height))
    bg.save(out)
    return HOUSE_PHOTO_TOP + fg.height + 8

def house_pos(photo_bottom):
    """ASS override placing a caption block top-centred on the black under the photo."""
    return f"{{\\an8\\pos(540,{max(HOUSE_TEXT_Y, photo_bottom + 90)})}}"

def house_black(out, dur):
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=black:s=1080x1920:r={FPS}:d={dur}",
         "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", out])
