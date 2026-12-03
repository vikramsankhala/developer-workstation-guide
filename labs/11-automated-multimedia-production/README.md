# Laboratory 11: Automated multimedia production

Chain text, images, audio and video into a pipeline with a human approval gate before anything leaves the studio.

**Time:** about 5 hours  
**Environment:** Labs\MultimediaAutomation\.venv

## The case

Each Friday the studio posts five 30-second tip videos. Making them by hand eats a full day and one always has a typo.

## You will be able to

- Drive a media pipeline from a data file
- Generate slides, images and clips consistently
- Extract text from images with OCR
- Require approval before publishing

## Worked laboratory

File: [`tip_factory.py`](tip_factory.py)

Output from the Linux test run:

```text
t1 rendered
t2 held for review
```

t1 is rendered as a 3-second vertical clip; t2 is held because nobody approved it.

**Prompt for an AI coding assistant**

```text
Extend tip_factory.py to read tips.csv, wrap long text so it never overflows, add a narration WAV when present, and write a manifest with file hashes.
```

**Verify:** A row without approval must produce no media file at all.

## Costs

### Free

- FFmpeg, ImageMagick, Pillow, NumPy, MoviePy, pydub, python-pptx, ReportLab, Tesseract, OpenCV, faster-whisper, pyttsx3, pytesseract

### Free tier or free with conditions

- Social platforms' posting APIs have their own quotas and terms (check before automating)

### Paid options

- Cloud text-to-speech voices
- Template-based video generation services
- Social media scheduling suites

## Software tutorials

### Free

#### ffmpeg

*Lite · Scoop*

**Case.** Mix narration over quiet background music.

PowerShell, not run:

```powershell
ffmpeg -i tip.mp4 -i voice.wav -i music.wav -filter_complex "[2:a]volume=0.12[m];[1:a][m]amix=inputs=2:duration=first[a]" -map 0:v -map "[a]" -c:v copy -shortest out.mp4
```

**Check.** Speech stays intelligible on a phone speaker.

#### imagemagick

*Lite · Scoop*

**Case.** Create a contact sheet of the week's thumbnails for approval.

PowerShell, not run:

```powershell
magick montage -label "%f" -tile 3x -geometry 320x320+8+8 *.png sheet.jpg
```

**Check.** One sheet shows every thumbnail with its file name.

#### pillow

*Lite · Python wheel*

**Case.** Wrap long tip text inside the frame.

File: [`tools/case_pillow.py`](tools/case_pillow.py)

```python
import textwrap
from PIL import Image, ImageDraw
tip="Always keep the original recording before you process anything at all"
lines=textwrap.wrap(tip,24); im=Image.new("RGB",(720,400),"white"); d=ImageDraw.Draw(im)
for i,l in enumerate(lines): d.text((40,40+i*52),l,fill="black",font_size=36)
print(len(lines), max(d.textlength(l,font_size=36) for l in lines) < 640)
```

Output from the Linux test run:

```text
3 True
```

**Check.** Every line fits the 640 px safe width.

#### numpy

*Lite · Python wheel*

**Case.** Make a gentle zoom effect from a still image.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
img=np.arange(100*100).reshape(100,100)
frames=[img[k:100-k, k:100-k] for k in range(0,10,2)]
print([f.shape[0] for f in frames])
```

Output from the Linux test run:

```text
[100, 96, 92, 88, 84]
```

**Check.** Crop size decreases steadily: 100 to 84.

#### moviepy

*Lite · Python wheel*

**Case.** Add the same outro to every clip.

File: [`tools/case_moviepy.py`](tools/case_moviepy.py)

```python
from moviepy import ColorClip, concatenate_videoclips
main=ColorClip((180,320),color=(31,58,95),duration=2); outro=ColorClip((180,320),color=(14,124,123),duration=1)
c=concatenate_videoclips([main,outro]); c.write_videofile("with_outro.mp4",fps=12,logger=None); print(c.duration)
```

Output from the Linux test run:

```text
3
```

**Check.** Three seconds total.

#### pydub

*Lite · Python wheel*

**Case.** Level all narration clips to the same average.

File: [`tools/case_pydub.py`](tools/case_pydub.py)

```python
from pydub.generators import Sine
a=Sine(300).to_audio_segment(duration=500).apply_gain(-30)
t=a.apply_gain(-18-a.dBFS); print(round(a.dBFS), round(t.dBFS))
```

Output from the Linux test run:

```text
-33 -18
```

**Check.** The quiet clip is raised to about -18 dBFS.

#### python-pptx

*Lite · Python wheel*

**Case.** Turn approved tips into a review deck.

File: [`tools/case_python-pptx.py`](tools/case_python-pptx.py)

```python
from pptx import Presentation
p=Presentation()
for tip in ["Pin versions","Back up weekly"]:
    s=p.slides.add_slide(p.slide_layouts[5]); s.shapes.title.text=tip
p.save("tips.pptx"); print(len(p.slides))
```

Output from the Linux test run:

```text
2
```

**Check.** One slide per tip.

#### reportlab

*Lite · Python wheel*

**Case.** Produce a printable approval sheet.

File: [`tools/case_reportlab.py`](tools/case_reportlab.py)

```python
from reportlab.pdfgen import canvas
c=canvas.Canvas("approve.pdf")
for i,t in enumerate(["t1 Pin versions","t2 Back up weekly"]):
    c.rect(72,720-i*30,10,10); c.drawString(90,720-i*30,t)
c.drawString(72,620,"Reviewer signature:"); c.save(); print("ok")
```

Output from the Linux test run:

```text
ok
```

**Check.** Each tip has a tick box and there is a signature line.

#### tesseract

*Full · Scoop*

**Case.** Old poster images hold dates that must be catalogued.

PowerShell, not run:

```powershell
tesseract poster.png out -l eng
Get-Content out.txt
```

**Check.** Dates are compared with the image by eye before entry.

**Cost and limits.** Install extra language data for Hindi or Marathi.

#### opencv-python

*Full · Python wheel*

**Case.** Reject blurred frames as thumbnails.

File: [`tools/case_opencv-python.py`](tools/case_opencv-python.py)

```python
import cv2, numpy as np
sharp=(np.indices((100,100)).sum(0)//10%2*255).astype(np.uint8)
blur=cv2.GaussianBlur(sharp,(15,15),0)
v=lambda i: cv2.Laplacian(i,cv2.CV_64F).var()
print(v(sharp)>5*v(blur))
```

Output from the Linux test run:

```text
True
```

**Check.** The sharp frame scores far higher.

#### faster-whisper

*Full · Python wheel*

**Case.** Auto-caption each tip before approval.

Steps, not run:

1. Transcribe the narration WAV with a small model on CPU.
2. Write WebVTT with the segment times.
3. Compare caption text with the script and flag differences.

**Check.** Every difference is resolved before release.

**Cost and limits.** Downloads weights on first use.

#### pyttsx3

*Full · Python wheel*

**Case.** Generate placeholder voice for layout tests.

Steps, not run:

1. Loop through approved rows.
2. engine.save_to_file(row["tip"], row["id"] + ".wav").
3. Call runAndWait once after the loop.

**Check.** One WAV per approved row and none for held rows.

#### pytesseract

*Full · Python wheel*

**Case.** Verify that rendered text matches the script.

File: [`tools/case_pytesseract.py`](tools/case_pytesseract.py)

```python
from PIL import Image, ImageDraw
import pytesseract
im=Image.new("RGB",(700,120),"white"); ImageDraw.Draw(im).text((20,30),"Pin your versions",fill="black",font_size=48)
print(pytesseract.image_to_string(im).strip())
```

Output from the Linux test run:

```text
Pin your versions
```

**Check.** The recognised text equals the script line.

**Cost and limits.** Needs the Tesseract program installed.

## Pitfalls

- Automation multiplies mistakes as fast as output
- Synthetic voices should be disclosed
- Check rights for every asset in the pipeline

## Checkpoint

1. Where is the human gate?
2. Why keep a manifest?
3. When does OCR need review?

<details><summary>Answers</summary>

1. Between assembly and publishing, recorded in data.
2. To know exactly which file was released and rebuild it.
3. Always for names, amounts and dates.

</details>
