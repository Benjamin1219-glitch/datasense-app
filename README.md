# DataSense — Unstructured Data Explorer

Analyze video, text, audio, and image data with a clean, modern Streamlit interface.

## Features
- **Video Analysis**: Preview, metadata, frame extraction, brightness/contrast metrics
- **Text Analysis**: Stats, word/char frequency, sentiment (TextBlob), keywords, **Text-to-Speech**, **Speech-to-Text**
- **Audio Analysis**: Playback, waveform, spectrogram, spectral features, **Speech-to-Text**
- **Image Analysis**: Metadata, color analysis, **AI background removal**, edge detection, filters, transformations
- Simulated placeholders for object detection and NER

## Requirements
- Python 3.9–3.12 (recommended)
- Windows PowerShell (this guide uses it)

## Setup (Windows PowerShell)

```powershell
# 1) Create and activate a virtual environment (recommended)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Upgrade pip
python -m pip install --upgrade pip

# 3) Install dependencies
pip install -r requirements.txt

# 4) (Optional) Download TextBlob corpora for better sentiment
python -m textblob.download_corpora

# 5) Run the app
streamlit run app.py
```

If Streamlit asks to open a browser, press Y or open the printed local URL.

## New Features: Text-to-Speech & Speech-to-Text

### 🔊 Text-to-Speech (TTS)
- Convert any text to natural-sounding speech
- 10+ languages supported (English, Spanish, French, German, Hindi, Japanese, etc.)
- Adjustable speech speed (normal/slow)
- Download generated audio as MP3
- Located in: **Text Analysis → Text-to-Speech tab**

### 🎤 Speech-to-Text (STT)
- Transcribe audio files to text
- Two recognition engines:
  - **Google Speech Recognition**: High accuracy (requires internet)
  - **Sphinx (CMU)**: Offline recognition
- Automatic noise adjustment
- Word frequency analysis from transcript
- Download transcript as text file
- Located in: **Audio Analysis → Transcription tab**

## Important Notes

### Audio Format Support
- **WAV, FLAC, AIFF**: Work immediately (no setup required) ✅
- **MP3, M4A, OGG**: Require FFmpeg installation 📦
- **Without FFmpeg**: Convert audio to WAV format before uploading
- **With FFmpeg**: All formats work automatically with conversion

See `AUDIO_FORMAT_GUIDE.md` for detailed format information.

### FFmpeg (Optional but Recommended)
- **Purpose**: Enables MP3/M4A/OGG formats for Speech-to-Text
- **Installation**: See `FFMPEG_INSTALL_GUIDE.md` for step-by-step instructions
- **Quick Install**: Download from https://www.gyan.dev/ffmpeg/builds/
- **Verification**: Run `ffmpeg -version` in PowerShell

### Other Dependencies
- **OpenCV**: Prebuilt wheel included in requirements
- **Librosa**: Audio analysis with `audioread` and `soundfile` backends
- **Speech Recognition**: Google engine requires internet; Sphinx works offline (less accurate)

## Troubleshooting
- If you see errors like "ImportError: ...", make sure the virtual environment is active and packages are installed.
- For NumPy build errors, ensure you have a recent pip and a compatible Python version.
- If files like `temp_video.mp4` or `temp_audio.mp3` remain locked, close the preview in the app and use the Clear buttons.

## Project structure
```
TEJA/
├─ app.py              # Streamlit app
├─ requirements.txt    # Python dependencies
└─ README.md           # Setup and usage
```
