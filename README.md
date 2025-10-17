# MeetingSummarizer

A lightweight set of scripts to transcribe meeting audio and produce concise summaries/notes.
# MeetingSummarizer

Convert meeting audio into transcripts and concise summaries (notes and action items).

This repository contains small, focused scripts to help you transcribe meeting recordings and generate readable summaries.

Highlights
- Transcribe audio files in `Audio/` to text.
- Summarize transcripts into meeting notes and action items.
- Uses Git LFS for large audio files to keep the repository lightweight.

Repository layout
- `transcribe_meetings.py` — transcribe audio files to text.
- `summarize_transcript.py` — summarize transcripts into concise meeting notes.
- `Audio/` — sample audio and test files.
- `gemini-key.json` — (not tracked) credentials / config for external APIs if used.

Prerequisites
- Python 3.9 or newer
- pip
- git
- git-lfs (if you plan to store large audio files in the repo)

Quick start
1. Create and activate a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install Python dependencies:

```powershell
pip install -r requirements.txt
```

3. Add an audio file to `Audio/` and run:

```powershell
python transcribe_meetings.py
python summarize_transcript.py
```

Notes about configuration
- Do not commit API keys or credentials to the repository. Keep them local and out of version control.
- This project may optionally use external APIs; if so, place credentials in `gemini-key.json` or set environment variables as required by your environment.

Git LFS (large audio files)
- This repository uses Git LFS to store large audio files. If you do not have Git LFS installed, follow instructions at https://git-lfs.github.com/ and run:

```powershell
git lfs install
```

Then ensure large audio files are tracked (example):

```powershell
git lfs track "Audio/*.mp3"
git add .gitattributes
```

Pushing to GitHub
- Add the remote and push your branch (replace `<user>` with your GitHub username):

```powershell
git remote add origin https://github.com/<user>/MeetingSummarizer.git
git branch -M main
git push -u origin main
```

If you are using Git LFS, `git push` will also upload LFS objects alongside commits.

Contribution and license
- Contributions are welcome — open issues for bugs or feature requests, and submit pull requests for changes.

Contact
- For help with pushing or setting up CI, create an issue or contact the repository owner.
