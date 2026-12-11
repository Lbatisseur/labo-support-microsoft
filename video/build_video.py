"""Monte la vidéo à partir des images slides/sNN_k.png (générées par build_slides.py + Chrome headless)."""
import subprocess
seq = [("s01_1",6),("s02_1",9),("s03_1",10),
       ("s04_1",3),("s04_2",4),("s04_3",4),("s04_4",5.5),
       ("s05_1",2.5),("s05_2",7),("s06_1",2.5),("s06_2",6),("s07_1",11),
       ("s08_1",2.5),("s08_2",9),("s09_1",3),("s09_2",9),
       ("s10_1",3.5),("s10_2",4.5),("s10_3",7),
       ("s11_1",4),("s11_2",4.5),("s11_3",6.5),
       ("s12_1",10),("s13_1",8)]
T = 0.5
args, fc = [], ""
for i,(img,d) in enumerate(seq):
    args += ["-loop","1","-framerate","30","-t",str(d),"-i",f"slides/{img}.png"]
    fc += f"[{i}:v]scale=1920:1080,setsar=1,format=yuv420p[i{i}];"
prev, offset = "i0", 0.0
for i in range(1,len(seq)):
    offset += seq[i-1][1] - T
    same = seq[i][0][:3] == seq[i-1][0][:3]
    fc += f"[{prev}][i{i}]xfade=transition={'fade' if same else 'fadeblack'}:duration={T}:offset={offset:.2f}[x{i}];"
    prev = f"x{i}"
total = sum(d for _,d in seq) - T*(len(seq)-1)
fc += f"[{prev}]fade=t=in:st=0:d=0.6,fade=t=out:st={total-0.8:.2f}:d=0.8[out]"
subprocess.run(["ffmpeg","-loglevel","error","-y",*args,"-filter_complex",fc,"-map","[out]","-r","30",
  "-c:v","libx264","-crf","20","-pix_fmt","yuv420p","-movflags","+faststart","demo-labo-support-microsoft.mp4"],check=True)
print(f"durée : {total:.0f} s")
