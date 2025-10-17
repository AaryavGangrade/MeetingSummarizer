# Meeting Summarizer

This repository contains scripts to transcribe and summarize meeting audio using local tools and Google generative APIs.

Contents
- `transcribe_meetings.py` — transcribe audio files to text.
- `summarize_transcript.py` — summarize transcripts into meeting notes.
- `Audio/` — sample audio and test files (large audio files are ignored by .gitignore).
- `gemini-key.json` — (private) API key file — excluded from the repo by `.gitignore`.

Quick start
1. Create and activate a Python virtual environment (optional but recommended):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies (use your environment's pip):

```powershell
pip install -r requirements.txt
```

3. Run transcription or summarization:

```powershell
python transcribe_meetings.py
python summarize_transcript.py
```

Notes
- Keep `gemini-key.json` private; it's excluded by the `.gitignore`.
- If you'd like, create a GitHub repository and push the code (see CONTRIBUTING or instructions below).
