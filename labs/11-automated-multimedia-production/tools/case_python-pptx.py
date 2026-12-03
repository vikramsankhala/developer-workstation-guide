from pptx import Presentation
p=Presentation()
for tip in ["Pin versions","Back up weekly"]:
    s=p.slides.add_slide(p.slide_layouts[5]); s.shapes.title.text=tip
p.save("tips.pptx"); print(len(p.slides))
