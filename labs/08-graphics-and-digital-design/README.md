# Laboratory 08: Graphics and digital design

Make visual assets that are editable, accessible and reproducible: source files kept, exports generated.

**Time:** about 4 hours  
**Environment:** Labs\Graphics\.venv

## The case

A workshop series needs a poster, 120 name badges, a diagram of the lab setup and social images, all in the same navy and teal.

## You will be able to

- Choose vector or raster correctly
- Batch-generate personalised graphics
- Export for print and screen with known dimensions
- Check contrast before publishing

## Worked laboratory

File: [`badges.py`](badges.py)

Output from the Linux test run:

```text
contrast 11.5
badge0.png (600, 360)
badge1.png (600, 360)
```

Contrast is well above 4.5 to 1, and two 600 by 360 badges are written.

**Prompt for an AI coding assistant**

```text
Extend badges.py to read names from a CSV, shrink the font for long names so nothing overflows, and produce an A4 sheet of eight badges as PDF.
```

**Verify:** Use a 40-character name and confirm it fits inside the badge.

## Costs

### Free

- GIMP, Inkscape, ImageMagick, Pillow, svgwrite, Krita, draw.io, scikit-image, CairoSVG, OpenCV

### Free tier or free with conditions

- Figma Starter appears under the Innovation laboratory; Canva-style web tools have free levels (check vendor terms)

### Paid options

- Adobe Photoshop and Illustrator
- Affinity and CorelDRAW (check current licensing)
- Paid stock image libraries

## Software tutorials

### Free

#### gimp

*Lite · Scoop*

**Case.** The venue photo is dim and has a stranger's face in the corner.

Steps, not run:

1. Duplicate the layer and adjust with Colours then Levels.
2. Blur the face with a selection and Gaussian blur.
3. Save the XCF source and export a JPEG copy.

**Check.** The face is unrecognisable in the exported file at full zoom.

#### inkscape

*Lite · Scoop*

**Case.** The studio logo arrives only as a small PNG.

Steps, not run:

1. Import it and trace by hand with paths, using brand hex colours.
2. Convert text to paths in a print copy only.
3. Export SVG and a 2000 px PNG.

**Check.** At 800 percent zoom the edges stay sharp.

#### imagemagick

*Lite · Scoop*

**Case.** Resize 300 workshop photos for the website.

PowerShell, not run:

```powershell
mkdir web
magick mogrify -path web -resize "1600x1600>" -quality 82 -strip *.jpg
magick identify -format "%f %wx%h\n" web\*.jpg
```

**Check.** No side exceeds 1600 px and location metadata is stripped.

#### pillow

*Lite · Python wheel*

**Case.** Add a title band to each social image.

File: [`tools/case_pillow.py`](tools/case_pillow.py)

```python
from PIL import Image, ImageDraw
im = Image.new("RGB",(1080,1080),"#F7F8FA"); d = ImageDraw.Draw(im)
d.rectangle([0,840,1080,1080], fill="#1F3A5F"); d.text((40,930),"Open Lab Saturday", fill="white", font_size=64)
im.save("post.png"); print(im.size, im.getpixel((10,1000)))
```

Output from the Linux test run:

```text
(1080, 1080) (31, 58, 95)
```

**Check.** Size 1080 square and the band pixel is navy (31, 58, 95).

#### svgwrite

*Lite · Python wheel*

**Case.** Generate a seating plan from a list of 24 seats.

File: [`tools/case_svgwrite.py`](tools/case_svgwrite.py)

```python
import svgwrite
d = svgwrite.Drawing("seats.svg", size=(520,360))
for n in range(24):
    x,y = 20+(n%6)*82, 20+(n//6)*82
    d.add(d.rect((x,y),(64,64), fill="#DDF0EF", stroke="#0E7C7B")); d.add(d.text(str(n+1),insert=(x+22,y+40)))
d.save(); print(open("seats.svg").read().count("<rect"))
```

Output from the Linux test run:

```text
24
```

**Check.** 24 seats are drawn.

#### krita

*Full · Scoop*

**Case.** An illustrator sketches a storyboard for an electricity lesson.

Steps, not run:

1. Create a 1920x1080 canvas with a grid of six panels.
2. Draw on separate layers per panel.
3. Save .kra and export flattened PNG.

**Check.** A colleague can narrate the lesson from the panels alone.

#### draw.io

*Full · Scoop*

**Case.** Document how the studio's machines, drive and cloud accounts connect.

Steps, not run:

1. Draw boxes for each machine and service, labelled with owner.
2. Mark every arrow with the protocol or data carried.
3. Save the .drawio file in Git and export SVG.

**Check.** Someone new can point to where backups go.

#### scikit-image

*Full · Python wheel*

**Case.** Count printed attendance marks on a scanned sheet.

File: [`tools/case_scikit-image.py`](tools/case_scikit-image.py)

```python
import numpy as np
from skimage import draw, measure
img = np.zeros((100,300), bool)
for x in (40,120,220):
    rr,cc = draw.disk((50,x),12); img[rr,cc]=True
print(measure.label(img).max())
```

Output from the Linux test run:

```text
3
```

**Check.** Three marks are counted.

#### cairosvg

*Full · Python wheel*

**Case.** SVG certificates must become print-ready PDF.

File: [`tools/case_cairosvg.py`](tools/case_cairosvg.py)

```python
import cairosvg
svg = '<svg xmlns="http://www.w3.org/2000/svg" width="842" height="595"><text x="80" y="300" font-size="40">Certificate</text></svg>'
cairosvg.svg2pdf(bytestring=svg.encode(), write_to="cert.pdf")
print(open("cert.pdf","rb").read(5))
```

Output from the Linux test run:

```text
b'%PDF-'
```

**Check.** The file begins with the PDF signature.

**Cost and limits.** Needs the Cairo native library on Windows.

#### opencv-python

*Full · Python wheel*

**Case.** Straighten a photographed whiteboard.

File: [`tools/case_opencv-python.py`](tools/case_opencv-python.py)

```python
import cv2, numpy as np
img = np.zeros((200,300),np.uint8); quad = np.float32([[40,30],[260,50],[250,180],[30,160]])
cv2.fillConvexPoly(img, quad.astype(int), 255)
M = cv2.getPerspectiveTransform(quad, np.float32([[0,0],[299,0],[299,199],[0,199]]))
print((cv2.warpPerspective(img,M,(300,200))>127).mean().round(2))
```

Output from the Linux test run:

```text
1.0
```

**Check.** Nearly the whole warped image is board.

## Pitfalls

- Raster logos blur when enlarged
- Colour in print differs from screen
- Fonts must be embedded or converted for print

## Checkpoint

1. When is vector better?
2. What contrast is expected for body text?
3. Why script badges?

<details><summary>Answers</summary>

1. Logos, diagrams and anything resized.
2. At least 4.5 to 1 under WCAG AA.
3. 120 manual edits invite spelling errors.

</details>
