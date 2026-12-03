from pydub.generators import Sine
a=Sine(300).to_audio_segment(duration=500).apply_gain(-30)
t=a.apply_gain(-18-a.dBFS); print(round(a.dBFS), round(t.dBFS))
