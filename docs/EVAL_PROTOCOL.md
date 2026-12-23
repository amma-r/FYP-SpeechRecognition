# Evaluation protocol (draft: freeze before training)

## Splits
- Primary: speaker-independent, leave-one-dysarthric-speaker-out. The test speaker never appears in training or validation.
- Validation speaker(s) come from the training speakers. Never tune on the test speaker.
- Optional secondary (speaker-adaptive): UASpeech blocks B1 + B3 train, B2 test. Report it separately.
- All microphone copies of one utterance stay in the same split.
- TORGO repeats prompts across speakers. Report results on all test utterances and on prompts unseen in training.

## Metrics
- WER and CER, per speaker, then averaged per severity group and overall (macro average over speakers).
- Isolated words and sentences reported separately.
- One fixed text normaliser for every model.

## Baselines
- Untuned Whisper-Small on identical test files.

## Edge metrics (target device only)
- Real-time factor, median and 95th percentile latency, peak RAM, model size on disk.
- Fix device, thread count, compute type and beam size. Warm up once, then time.

## Reproducibility
- Save split files as CSV in Git (IDs only, no audio). Log seed, commit hash and config for every run.