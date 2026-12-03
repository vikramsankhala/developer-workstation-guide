import cairosvg
svg = '<svg xmlns="http://www.w3.org/2000/svg" width="842" height="595"><text x="80" y="300" font-size="40">Certificate</text></svg>'
cairosvg.svg2pdf(bytestring=svg.encode(), write_to="cert.pdf")
print(open("cert.pdf","rb").read(5))
