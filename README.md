# Dysarthria ASR

Speech-to-text for people with dysarthria (slurred or unclear speech). We fine-tune OpenAI's Whisper-Small model and run it on an ordinary computer, so audio never has to go to an outside server.

**Status:** setup stage. The model and API are not built yet.

## How it works

1. The user records or uploads audio in the web app (frontend).
2. The frontend sends it to our API (backend).
3. The API runs the model and returns the text.
4. The frontend shows the text.

The frontend and API run on the same computer for the demo. Model training happens separately on Kaggle.

## Who does what

| Part | Folder | Tools |
|---|---|---|
| Frontend | `frontend/` | React, TypeScript |
| API, training, evaluation | `backend/` | Python, FastAPI, PyTorch |
| Shared notes and API contract | `docs/` | Markdown |

## Frontend guide

Suggested libraries (all free; pre-built ones are welcome):

- **Vite** with the `react-ts` template to create the project
- **shadcn/ui** (with Tailwind CSS) for buttons, cards and other components
- **react-dropzone** for file upload
- The browser's built-in **MediaRecorder** for microphone recording

Screens for version 1:

- Record or upload audio, with playback
- Loading state while transcribing
- Transcript with a copy button and the processing time
- Clear error messages

Please design for users who may also have limited motor control: large buttons, few steps, full keyboard support, and no time limit or "hold to record" button.

## API contract

Base URL during development: `http://localhost:8000`

### POST /transcribe

Send `multipart/form-data` with one field, `file` (`.wav` from upload, or `.webm` / `.ogg` / `.mp4` from browser recording).

Success (200):

```json
{ "text": "hello there", "processing_seconds": 1.8 }
```

Error (400 for bad input, 500 for server failure):

```json
{ "error": "Could not read the audio file" }
```

Until the API is ready, the frontend should use a fake function that waits 2 seconds and returns the success example. The real call replaces only that function.

The frontend runs on `http://localhost:5173`; the backend will allow requests from it. Any change to this contract is agreed by both sides first.

## Git rules

- Do not push directly to `main`.
- Use branches such as `frontend/record-button` or `backend/transcribe-api`.
- Open a pull request and have one teammate check it.
- Never commit datasets, voice recordings, model weights, passwords or keys.

## Data and privacy

We train on the TORGO dataset (free for academic, non-profit use) and plan to add UASpeech if access is granted. Dataset files are not shared through this repo. The app should not save users' recordings.