# 05. Whisper Transcription & Translation

A Streamlit app that accepts an uploaded audio file and produces both a transcription (in the spoken language) and an English translation, using OpenAI's [Whisper](https://github.com/openai/whisper) model.

## What it does

- Lets the user upload an audio file through a Streamlit form
- Saves the upload to a temporary file
- Runs Whisper's `base` ASR model twice:
  - `speech_to_text()` — transcribes the audio in its original language
  - `speech_to_translation()` — transcribes and translates the audio into English
- Saves both outputs as `.txt` files under `transcriptions/`
- Displays the original transcript, the translated transcript, and an audio player in the browser

## Tech used

- `streamlit` — browser UI
- `whisper` — automatic speech recognition (OpenAI's open-source Whisper model, run locally)
- `python-dotenv` — environment variable loading

## Setup

```bash
cd 05.whisper_translate_Translate_ASR
python -m venv env

# Windows (PowerShell)
.\env\Scripts\activate

# macOS/Linux
source env/bin/activate

pip install -r requirements.txt
```

> Whisper also requires [FFmpeg](https://ffmpeg.org/) to be installed and on your system `PATH`, since it's used to decode audio files.

No API key is required for this project — Whisper runs locally. A `.env` file isn't needed unless you're combining this with other projects in the repo.

## Run

```bash
streamlit run mainProgram.py
```

Upload an audio file (see `SampleAudios/` for examples) and click **Submit** to transcribe and translate it.

## How it works

- `mainProgram.py` — Streamlit front end: handles file upload, writes it to a temp file, calls the transcription/translation functions, and displays results
- `supportFunctions.py` — loads the Whisper `base` model and exposes `speech_to_text()`, `speech_to_translation()`, and `save_file()`

## Notes

- The `base` Whisper model is used for speed; swapping in `small`, `medium`, or `large` will trade runtime for accuracy.
- Sample audio clips are provided under `SampleAudios/` for quick testing.
