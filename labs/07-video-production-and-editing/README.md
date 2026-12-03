# Laboratory 07: Video production and editing

Record, cut, caption, compress and check video, with scripted steps for anything done more than twice.

**Time:** about 6 hours  
**Environment:** Labs\Video\.venv

## The case

A three-hour classroom recording must become eight captioned lessons by Monday, playable on a basic phone over patchy mobile data.

## You will be able to

- Record screen and voice reliably
- Cut and transcode with repeatable commands
- Create and validate captions
- Check output size, duration and sound before release

## Worked laboratory

File: [`make_clip.py`](make_clip.py)

Output from the Linux test run:

```text
duration 2.0 fps 24.0
captions 2
```

Duration 2.0 seconds at 24 frames per second, with two captions that do not overlap.

**Prompt for an AI coding assistant**

```text
Add a QA function to make_clip.py that fails if captions overlap, run past the video end, or exceed 17 characters per second. Show one failing and one passing case.
```

**Verify:** A caption ending at 2.5 seconds on a 2-second video must be rejected.

## Costs

### Free

- FFmpeg, VLC, OBS Studio, Kdenlive, MoviePy, imageio, imageio-ffmpeg, Shotcut, HandBrake, Subtitle Edit, ShareX, ScreenToGif, PyAV, OpenCV, PySceneDetect, webvtt-py

### Free tier or free with conditions

- Free video hosting platforms have their own terms and limits (check before uploading learner content)

### Paid options

- Adobe Premiere Pro
- DaVinci Resolve Studio (a free edition also exists)
- Camtasia
- Paid video hosting

## Software tutorials

### Free

#### ffmpeg

*Lite · Scoop*

**Case.** Cut lesson 3 from the long recording and make it phone sized.

PowerShell, not run:

```powershell
ffmpeg -ss 00:41:10 -to 00:55:30 -i class.mkv -vf scale=-2:480 -c:v libx264 -crf 26 -c:a aac -b:a 96k -movflags +faststart lesson03.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 lesson03.mp4
```

**Check.** Duration is about 860 seconds and the size fits the data budget.

#### vlc

*Lite · Scoop*

**Case.** A school reports that lesson 3 will not play.

Steps, not run:

1. Open the file and view Tools then Codec Information.
2. Load the .vtt file as a subtitle track.
3. Test on the school's oldest PC.

**Check.** Video, audio and captions all play on the target machine.

#### obs-studio

*Lite · Scoop*

**Case.** Record slides, webcam and demo terminal together.

Steps, not run:

1. Create a scene with Display Capture, Video Capture and a microphone source.
2. Set output to MKV, 1080p at 30 fps, and check meters peak in the yellow.
3. Record a 20-second test and watch it before the real take.

**Check.** The test has readable terminal text and clean audio.

#### kdenlive

*Lite · Scoop*

**Case.** Remove false starts and add title cards to eight lessons.

Steps, not run:

1. Create a project with a profile matching the footage and enable proxy clips.
2. Cut with the razor tool, add a title clip, keep voice on one track.
3. Render with the MP4 preset to a new folder.

**Check.** No black gaps at cuts and titles are legible on a phone.

#### moviepy

*Lite · Python wheel*

**Case.** Every lesson needs the same two-second branded opener.

File: [`tools/case_moviepy.py`](tools/case_moviepy.py)

```python
from moviepy import ColorClip, concatenate_videoclips
a = ColorClip((256,144), color=(31,58,95), duration=1)
b = ColorClip((256,144), color=(14,124,123), duration=2)
v = concatenate_videoclips([a,b]); v.write_videofile("opened.mp4", fps=24, logger=None)
print(v.duration)
```

Output from the Linux test run:

```text
3
```

**Check.** Total duration is 3 seconds.

#### imageio

*Lite · Python wheel*

**Case.** Pull one thumbnail frame from the middle of a lesson.

File: [`tools/case_imageio.py`](tools/case_imageio.py)

```python
import numpy as np, imageio.v3 as iio
iio.imwrite("t.mp4", np.full((24,64,64,3),120,np.uint8), fps=12)
frame = iio.imread("t.mp4", index=12)
iio.imwrite("thumb.png", frame); print(frame.shape)
```

Output from the Linux test run:

```text
(64, 64, 3)
```

**Check.** A 64 by 64 colour image is saved.

#### imageio-ffmpeg

*Lite · Python wheel*

**Case.** A script must find a working FFmpeg on a machine where PATH is unknown.

File: [`tools/case_imageio-ffmpeg.py`](tools/case_imageio-ffmpeg.py)

```python
import imageio_ffmpeg
print(imageio_ffmpeg.get_ffmpeg_version())
```

Output from the Linux test run:

```text
6.1.1-3ubuntu5
```

**Check.** A version string prints from the bundled binary.

#### shotcut

*Full · Scoop*

**Case.** A volunteer editor needs a simple colour correction on a yellow-lit room.

Steps, not run:

1. Add the clip, open Filters and apply White Balance by picking a white wall.
2. Compare with split view or by toggling the filter.
3. Export with the default H.264 preset.

**Check.** Skin tones look natural on two different screens.

#### handbrake

*Full · Scoop*

**Case.** Compress the whole folder for a low-bandwidth school.

Steps, not run:

1. Load the folder as a batch source.
2. Choose a 480p preset, constant quality, AAC audio.
3. Add all to queue and encode to a new folder.

**Check.** Total size falls within the budget and text remains readable.

#### subtitle-edit

*Full · Scoop*

**Case.** Machine captions mis-spell technical terms and run too fast.

Steps, not run:

1. Open video and SRT together.
2. Run spell check and the Fix common errors tool, then review reading speed warnings.
3. Save as SRT and WebVTT.

**Check.** No line exceeds the reading-speed limit you set.

#### sharex

*Full · Scoop*

**Case.** Support notes need annotated screenshots of an install error.

Steps, not run:

1. Capture a region, then blur names and keys in the editor.
2. Add one arrow and a short label.
3. Save locally with automatic upload switched off.

**Check.** No personal data is visible and nothing left the machine.

#### screentogif

*Full · Scoop*

**Case.** A three-step menu action needs a tiny looping demonstration.

Steps, not run:

1. Record only the menu area.
2. Delete idle frames in the editor and add a one-second pause at the end.
3. Export as GIF or short video.

**Check.** The file is under 2 MB and the click target is visible.

#### av

*Full · Python wheel*

**Case.** List every stream in a file before the pipeline touches it.

File: [`tools/case_av.py`](tools/case_av.py)

```python
import numpy as np, imageio.v3 as iio, av
iio.imwrite("s.mp4", np.zeros((12,64,64,3),np.uint8), fps=12)
with av.open("s.mp4") as c:
    for s in c.streams: print(s.type, s.codec_context.name, s.frames)
```

Output from the Linux test run:

```text
video h264 12
```

**Check.** One video stream with 12 frames.

#### opencv-python

*Full · Python wheel*

**Case.** Detect lesson segments where the camera lens stayed covered.

File: [`tools/case_opencv-python.py`](tools/case_opencv-python.py)

```python
import cv2, numpy as np
for name, img in (("covered", np.full((90,160,3),3,np.uint8)), ("room", np.random.default_rng(0).integers(40,200,(90,160,3)).astype(np.uint8))):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); print(name, "dark" if g.mean() < 15 else "ok")
```

Output from the Linux test run:

```text
covered dark
room ok
```

**Check.** Only the covered frame is flagged.

#### scenedetect

*Full · Python wheel*

**Case.** Find slide changes to propose lesson cut points.

File: [`tools/case_scenedetect.py`](tools/case_scenedetect.py)

```python
import numpy as np, imageio.v3 as iio
from scenedetect import detect, ContentDetector
f = np.zeros((90,64,64,3),np.uint8); f[30:60]=(200,40,40); f[60:]=(230,230,230)
iio.imwrite("sc.mp4", f, fps=30)
print([round(a.seconds,1) for a,b in detect("sc.mp4", ContentDetector())])
```

Output from the Linux test run:

```text
[0.0, 1.0, 2.0]
```

**Check.** Cuts at 0, 1 and 2 seconds.

#### webvtt-py

*Full · Python wheel*

**Case.** The client supplies SRT but the web player needs WebVTT.

File: [`tools/case_webvtt-py.py`](tools/case_webvtt-py.py)

```python
import webvtt
open("c.srt","w").write("1\n00:00:00,000 --> 00:00:02,000\nWelcome\n")
webvtt.from_srt("c.srt").save("c.vtt")
print(open("c.vtt").read().split()[0], webvtt.read("c.vtt")[0].text)
```

Output from the Linux test run:

```text
WEBVTT Welcome
```

**Check.** The file starts with WEBVTT and keeps the text.

## Pitfalls

- Variable frame rate recordings drift out of sync
- Burned-in captions cannot be switched off or corrected cheaply
- Check music and image licences

## Checkpoint

1. Why prefer sidecar captions?
2. What does CRF control?
3. Why record in MKV?

<details><summary>Answers</summary>

1. They can be fixed, translated and read by assistive tools.
2. Quality-targeted compression; higher means smaller and worse.
3. A crash does not destroy the whole file; remux to MP4 afterwards.

</details>
