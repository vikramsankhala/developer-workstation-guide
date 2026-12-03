import svgwrite
d = svgwrite.Drawing("seats.svg", size=(520,360))
for n in range(24):
    x,y = 20+(n%6)*82, 20+(n//6)*82
    d.add(d.rect((x,y),(64,64), fill="#DDF0EF", stroke="#0E7C7B")); d.add(d.text(str(n+1),insert=(x+22,y+40)))
d.save(); print(open("seats.svg").read().count("<rect"))
