from pydub import AudioSegment
from pydub.generators import Sine
intro = Sine(660).to_audio_segment(duration=800).fade_out(200)
talk = Sine(220).to_audio_segment(duration=2000).fade_in(100)
out = intro.append(talk, crossfade=150); out.export("joined.wav", format="wav")
print(len(out))
