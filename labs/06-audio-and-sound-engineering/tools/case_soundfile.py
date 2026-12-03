import soundfile as sf, numpy as np
sf.write("a.wav", np.zeros(8000), 8000)
i = sf.info("a.wav"); print(i.samplerate, i.channels, i.duration, i.subtype)
