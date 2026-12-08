import subprocess
from PIL import Image
ts=[1,3,5,8,14,20,22,26];sh=Image.new('RGB',(540*4,960*2))
for i,t in enumerate(ts):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i','madinet-masr_silent.mp4','-frames:v','1','-vf','scale=540:-1',f'chk/t{t}.png'])
    sh.paste(Image.open(f'chk/t{t}.png'),((i%4)*540,(i//4)*960))
sh.save('chk/sheet.png')
