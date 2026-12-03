import hashlib, csv, subprocess, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
run = lambda *a: subprocess.run([FF,"-y","-v","error",*a], check=True)
run("-f","lavfi","-i","testsrc=size=640x360:rate=24:duration=12",
    "-f","lavfi","-i","sine=frequency=300:duration=12","-shortest","-pix_fmt","yuv420p","raw.mp4")
cuts = [("L01",0,5,"yes"),("L02",5,12,"yes"),("L03",2,4,"no")]
rows = []
for lid, a, b, ok in cuts:
    if ok != "yes": print(lid,"held"); continue
    run("-ss",str(a),"-i","raw.mp4","-t",str(b-a),"-af","loudnorm=I=-16:TP=-1.5",
        "-ar","48000","-c:v","libx264","-crf","28","-pix_fmt","yuv420p",lid+".mp4")
    data = open(lid+".mp4","rb").read()
    assert len(data) < 25_000_000, "over size budget"
    rows.append([lid, b-a, len(data), hashlib.sha256(data).hexdigest()[:12]])
with open("manifest.csv","w",newline="") as f:
    w = csv.writer(f); w.writerow(["lesson","seconds","bytes","sha256"]); w.writerows(rows)
print("released", [r[0] for r in rows])
