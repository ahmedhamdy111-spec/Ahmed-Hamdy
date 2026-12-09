// Smoke test: Arabic text, a counting number, a spring-in photo and a stamp.
import { AbsoluteFill, Img, staticFile, useCurrentFrame, spring, useVideoConfig, interpolate } from 'remotion';
const font = `@font-face{font-family:C;src:url(${staticFile('Cairo-Black.ttf')})}`;
export const Test = () => {
  const f = useCurrentFrame(), { fps } = useVideoConfig();
  const s = spring({ frame: f, fps, config: { damping: 12 } });
  const n = Math.round(interpolate(f, [0, 30], [0, 3000], { extrapolateRight: 'clamp' }));
  const st = spring({ frame: f - 35, fps, config: { damping: 9, stiffness: 200 } });
  return (
    <AbsoluteFill style={{ background: '#000', fontFamily: 'C', color: '#fff', direction: 'rtl' }}>
      <style>{font}</style>
      <Img src={staticFile('PHOTO')} style={{ position: 'absolute', top: 350, left: 90, width: 900, height: 620, objectFit: 'cover', transform: `scale(${s}) rotate(${-4 * s}deg)`, border: '22px solid #f3f0e8' }} />
      <div style={{ position: 'absolute', top: 820, left: 150, border: '12px solid #e40001', color: '#e40001', fontSize: 100, padding: '0 30px', borderRadius: 16, transform: `rotate(-13deg) scale(${2.2 - 1.2 * st})`, opacity: st }}>اتسلم ✓</div>
      <div style={{ position: 'absolute', top: 1150, width: '100%', textAlign: 'center', fontSize: 260, color: '#e40001', direction: 'ltr' }}>{n.toLocaleString('en-US')}</div>
      <div style={{ position: 'absolute', top: 1500, width: '100%', textAlign: 'center', fontSize: 120 }}>فدان</div>
    </AbsoluteFill>
  );
};
