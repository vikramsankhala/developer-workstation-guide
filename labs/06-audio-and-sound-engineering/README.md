# Laboratory 06: Audio and sound engineering

Capture, clean, measure, level and transcribe sound, keeping the untouched original beside every processed file.

**Time:** about 4 hours  
**Environment:** Labs\Audio\.venv

## The case

Meridian Ghat records 40 lecture segments in a room with a ceiling fan. Listeners complain that volume jumps and the first words are buried in hum.

## You will be able to

- Generate and inspect audio as arrays
- Normalise loudness to a stated target
- Remove hum without destroying speech
- Produce a transcript that a person checks

## Worked laboratory

File: [`clean_tone.py`](clean_tone.py)

Output from the Linux test run:

```text
hum/speech before 2.0
hum/speech after  0.0276
```

The ratio falls from 2.0 to nearly zero while the 440 Hz tone remains.

**Prompt for an AI coding assistant**

```text
Extend clean_tone.py to process every WAV in a folder, write results to a new folder, and print a CSV of peak level and hum ratio before and after. Never overwrite a source file.
```

**Verify:** Checksums of the source folder must be unchanged after the run.

## Costs

### Free

- FFmpeg, Audacity, NumPy, SciPy, soundfile, pydub, librosa, sounddevice, music21, faster-whisper, Vosk, pyttsx3

### Free tier or free with conditions

- None of this laboratory's catalogue entries depends on a free tier

### Paid options

- Adobe Audition
- iZotope RX repair tools
- Cloud speech-to-text APIs (check vendor pricing and free allowances)

## Software tutorials

### Free

#### ffmpeg

*Lite · Scoop*

**Case.** All 40 segments must sit at the same perceived loudness for the course player.

PowerShell, not run:

```powershell
ffmpeg -i raw.wav -af "highpass=f=80,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 level.wav
ffmpeg -i level.wav -af ebur128 -f null NUL
```

**Check.** The measured integrated loudness is close to -16 LUFS.

#### audacity

*Lite · Scoop*

**Case.** A guest speaker coughs mid-sentence and the fan hum varies.

Steps, not run:

1. Import the file and save a project copy.
2. Select two seconds of room noise, then use Noise Reduction: get the profile, apply gently to the whole track.
3. Delete the cough, add a 10 ms crossfade, export a new WAV.

**Check.** Headphone comparison shows less hiss and no watery artefacts.

#### numpy

*Lite · Python wheel*

**Case.** Find segments where the speaker sat too far from the microphone.

File: [`tools/case_numpy.py`](tools/case_numpy.py)

```python
import numpy as np
x = np.r_[0.3*np.ones(1000), 0.02*np.ones(1000)]
rms = np.sqrt((x.reshape(-1,500)**2).mean(axis=1))
print(np.round(20*np.log10(rms),1))
```

Output from the Linux test run:

```text
[-10.5 -10.5 -34.  -34. ]
```

**Check.** The quiet half reads about 24 dB lower.

#### scipy

*Lite · Python wheel*

**Case.** Which frequency is the annoying whistle?

File: [`tools/case_scipy.py`](tools/case_scipy.py)

```python
import numpy as np
from scipy.signal import welch
sr=8000; t=np.arange(sr)/sr
x=np.sin(2*np.pi*2350*t)+0.1*np.random.default_rng(0).normal(size=sr)
f,p=welch(x,sr,nperseg=1024); print(round(f[p.argmax()]))
```

Output from the Linux test run:

```text
2352
```

**Check.** The peak is within 8 Hz of 2350.

#### soundfile

*Lite · Python wheel*

**Case.** Reject uploads with the wrong sample rate before processing.

File: [`tools/case_soundfile.py`](tools/case_soundfile.py)

```python
import soundfile as sf, numpy as np
sf.write("a.wav", np.zeros(8000), 8000)
i = sf.info("a.wav"); print(i.samplerate, i.channels, i.duration, i.subtype)
```

Output from the Linux test run:

```text
8000 1 1.0 PCM_16
```

**Check.** Rate 8000, one channel, one second.

#### pydub

*Lite · Python wheel*

**Case.** Join an intro jingle, the lecture and a closing line with fades.

File: [`tools/case_pydub.py`](tools/case_pydub.py)

```python
from pydub import AudioSegment
from pydub.generators import Sine
intro = Sine(660).to_audio_segment(duration=800).fade_out(200)
talk = Sine(220).to_audio_segment(duration=2000).fade_in(100)
out = intro.append(talk, crossfade=150); out.export("joined.wav", format="wav")
print(len(out))
```

Output from the Linux test run:

```text
2650
```

**Check.** Length is 2650 ms, the sum less the crossfade.

**Cost and limits.** Compressed formats need FFmpeg on PATH.

#### librosa

*Full · Python wheel*

**Case.** Cut long silences from a two-hour recording.

File: [`tools/case_librosa.py`](tools/case_librosa.py)

```python
import numpy as np, librosa
sr=16000; tone=np.sin(2*np.pi*300*np.arange(sr)/sr)
y=np.r_[tone, np.zeros(sr*2), tone].astype("float32")
print([(round(a/sr,1), round(b/sr,1)) for a,b in librosa.effects.split(y, top_db=30)])
```

Output from the Linux test run:

```text
[(np.float64(0.0), np.float64(1.1)), (np.float64(2.9), np.float64(4.0))]
```

**Check.** Two voiced intervals, with the two-second gap excluded.

#### sounddevice

*Full · Python wheel*

**Case.** A pre-flight check must confirm the right microphone before a guest arrives.

Steps, not run:

1. Run python -m sounddevice to list devices and note the input index.
2. Record five seconds with sd.rec at 48000 Hz after sd.default.device is set.
3. Print the peak level and play it back.

**Check.** Peak sits well below 1.0 and clearly above the noise floor.

**Cost and limits.** Needs real audio hardware.

#### music21

*Full · Python wheel*

**Case.** The music appreciation module needs a scale transposed for a singer.

File: [`tools/case_music21.py`](tools/case_music21.py)

```python
from music21 import scale, pitch, interval
s = scale.MajorScale("C")
print([str(interval.Interval("M2").transposePitch(p)) for p in s.getPitches("C4","C5")])
```

Output from the Linux test run:

```text
['D4', 'E4', 'F#4', 'G4', 'A4', 'B4', 'C#5', 'D5']
```

**Check.** The result is D major with F sharp and C sharp.

#### faster-whisper

*Full · Python wheel*

**Case.** Draft captions for a Hindi-English lecture on the studio laptop, with no upload.

Steps, not run:

1. Load WhisperModel("small", device="cpu", compute_type="int8").
2. Call transcribe on the cleaned file and write start, end and text to CSV.
3. Have a bilingual reviewer correct ten minutes and record the error count.

**Check.** The error rate on the reviewed sample is stated with the captions.

**Cost and limits.** The first run downloads model weights.

#### vosk

*Full · Python wheel*

**Case.** An offline kiosk must understand a handful of spoken commands.

Steps, not run:

1. Download a small language model once and record its source.
2. Create KaldiRecognizer with a restricted word list.
3. Feed 16 kHz mono audio and test 20 commands from three speakers.

**Check.** Recognition rate per speaker is tabled, including failures.

#### pyttsx3

*Full · Python wheel*

**Case.** Produce a quick scratch narration to time slides before the presenter records.

Steps, not run:

1. Create engine = pyttsx3.init() and set rate to 165.
2. Call engine.save_to_file(text, "scratch.wav") then engine.runAndWait().
3. Measure the duration and adjust the script.

**Check.** The scratch track length matches the slide plan within 10 percent.

**Cost and limits.** Voices depend on what Windows has installed.

## Pitfalls

- Normalising peaks is not the same as normalising loudness
- Over-filtering makes voices thin
- Record consent before recording people

## Checkpoint

1. Why keep the raw file?
2. What is LUFS?
3. Can a transcript be published unread?

<details><summary>Answers</summary>

1. Processing is lossy and you may need to redo it.
2. A loudness measure that models perception better than peak level.
3. No. Names, numbers and technical terms need a human check.

</details>
