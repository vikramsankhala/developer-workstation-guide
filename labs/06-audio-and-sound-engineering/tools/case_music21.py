from music21 import scale, pitch, interval
s = scale.MajorScale("C")
print([str(interval.Interval("M2").transposePitch(p)) for p in s.getPitches("C4","C5")])
