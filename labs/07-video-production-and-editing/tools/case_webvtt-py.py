import webvtt
open("c.srt","w").write("1\n00:00:00,000 --> 00:00:02,000\nWelcome\n")
webvtt.from_srt("c.srt").save("c.vtt")
print(open("c.vtt").read().split()[0], webvtt.read("c.vtt")[0].text)
