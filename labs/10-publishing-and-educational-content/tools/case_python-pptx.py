from pptx import Presentation
p=Presentation(); s=p.slides.add_slide(p.slide_layouts[1])
s.shapes.title.text="Attendance reached 86% this week"; s.placeholders[1].text="Batch A 91%\nBatch B 79%"
p.save("week.pptx"); print(Presentation("week.pptx").slides[0].shapes.title.text)
