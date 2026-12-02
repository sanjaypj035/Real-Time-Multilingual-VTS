# Real-Time Multilingual Video Summarizer

A web application for processing video content into transcripts and summaries, with multilingual translation support. The project contains a React frontend and a Python FastAPI backend.

## Project structure

- `main.py` – FastAPI backend and video-processing endpoints
- `transcribe.py` – standalone Whisper transcription test script
- `src/` – React frontend
- `public/` – frontend public assets
- `requirements.txt` – Python dependencies
- `package.json` – frontend dependencies and scripts

## Prerequisites

- Python 3.10 or a compatible version
- Node.js and npm
- FFmpeg installed and available on your system PATH
- A working internet connection for video download and translation features

## Run locally

### 1. Backend

Open a terminal in the project root:

```bash
python -m venv venv
```

Activate the environment:

**Windows**
```powershell
venv\Scripts\activate
```

**macOS/Linux**
```bash
source venv/bin/activate
```

Install Python dependencies and start the API:

```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 2. Frontend

Open a second terminal in the project root:

```bash
npm install
npm start
```

The React development server normally opens at `http://localhost:3000`. The frontend uses `http://localhost:8000` as its default backend URL. To use a different backend URL, configure `REACT_APP_API_URL` in the frontend environment.

## Notes

- The SQLite database is created by the backend when it runs; the local database file is intentionally not included in this repository.
- Do not commit passwords, session tokens, API keys, personal data, local databases, virtual environments, `node_modules`, or generated files.
- Confirm that you have permission to publish any video, audio, dataset, or other third-party material included in the project.
- Model downloads and video processing may require significant disk space and memory.

## Project status

This repository contains the source files provided for the UG project. Test the installation and processing workflow in a clean environment before describing the project as fully reproducible.
