# 04. Image Generation Gallery

A Streamlit app that generates images from text prompts using DALL·E 3, saves them locally, and displays a running gallery of everything generated so far.

## What it does

- Takes a text prompt from the user via a Streamlit form
- Calls `images.generate()` with the `dall-e-3` model to produce a 1024×1024 image
- Downloads the generated image and saves it into the local `gallery/` folder, named after the prompt
- Renders a two-column gallery of every image saved in `gallery/` so far

## Tech used

- `streamlit` — browser UI
- `openai` — image generation API
- `Pillow` — image loading/resizing for the gallery
- `requests` — downloading the generated image
- `python-dotenv` — environment variable loading

## Setup

```bash
cd 04.imageGeneration_imageCollection
python -m venv env

# Windows (PowerShell)
.\env\Scripts\activate

# macOS/Linux
source env/bin/activate

pip install -r requirements.txt
```

Create a `.env` file in this folder:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

Make sure a `gallery/` folder exists in this directory (it's created automatically the first time an image is downloaded, but you can also create it manually).

## Run

```bash
streamlit run mainCode.py
```

## How it works

- `handler.py` — `generate_image()` calls the OpenAI Images API; `downloadFile()` saves the returned image URL to disk; `get_files()` lists everything currently in `gallery/` for display
- `mainCode.py` — Streamlit form for the prompt, calls the generation + save flow, and renders the gallery in a two-column grid

## Notes

- Generated images are named from the prompt text, so very long or special-character prompts may produce unwieldy filenames — consider slugifying/truncating if you extend this.
- Images already committed under `gallery/` are sample outputs; the `.gitignore` at the repo root prevents *new* generated images from being committed automatically.
