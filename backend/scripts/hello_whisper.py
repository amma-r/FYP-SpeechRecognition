"""Phase 0 check: transcribe one file on CPU and report speed, memory and WER.

Usage: python hello_whisper.py audio.wav ["reference transcript"]
"""
import sys
import time

import jiwer
import psutil
from faster_whisper import WhisperModel
from faster_whisper.audio import decode_audio

if len(sys.argv) < 2:
    sys.exit(__doc__)

audio = decode_audio(sys.argv[1], sampling_rate=16000)
duration = len(audio) / 16000

model = WhisperModel("small.en", device="cpu", compute_type="int8")

start = time.perf_counter()
segments, _ = model.transcribe(audio, language="en", beam_size=5)
text = " ".join(s.text.strip() for s in segments)  # decoding happens here
elapsed = time.perf_counter() - start

print(f"Transcript: {text}")
print(f"Audio {duration:.2f}s | inference {elapsed:.2f}s | RTF {elapsed / duration:.2f}")
print(f"Memory in use: {psutil.Process().memory_info().rss / 1e6:.0f} MB")

if len(sys.argv) > 2:
    normalise = jiwer.Compose([
        jiwer.ToLowerCase(),
        jiwer.RemovePunctuation(),
        jiwer.RemoveMultipleSpaces(),
        jiwer.Strip(),
    ])
    print(f"WER: {jiwer.wer(normalise(sys.argv[2]), normalise(text)):.2%}")