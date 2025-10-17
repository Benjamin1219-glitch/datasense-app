# 🔧 Speech-to-Text: Audio Format Guide

## 📊 Format Compatibility

### ✅ Works Without FFmpeg (Native Support)
These formats work directly with SpeechRecognition library:
- **WAV** (PCM) - Recommended
- **FLAC** - Good quality
- **AIFF/AIFF-C** - Mac format

### 📦 Requires FFmpeg Installation
These formats need FFmpeg for automatic conversion:
- **MP3** - Most common
- **M4A** - Apple/iPhone format
- **OGG** - Open format
- **Other formats** - AAC, WMA, etc.

## � Two Ways to Use Speech-to-Text

### Option 1: Use WAV Format (Zero Setup Required!) ⭐

**This is the EASIEST option:**
1. Convert your MP3/M4A audio to WAV format first
2. Upload the WAV file - it will work immediately!

**How to convert to WAV:**
- **Online Converters** (free, no installation):
  - https://cloudconvert.com/mp3-to-wav
  - https://online-audio-converter.com/
  - https://convertio.co/mp3-wav/
  
- **VLC Media Player** (free desktop app):
  1. Open VLC → Media → Convert/Save
  2. Add your audio file
  3. Convert → Profile: "Audio - CD"
  4. Start conversion

- **Windows Built-in**:
  - Use Voice Recorder app (records as M4A)
  - Or use the app's Text-to-Speech tab to generate WAV test files!

**Benefits:**
- ✅ No FFmpeg installation needed
- ✅ Works immediately on any computer
- ✅ Most reliable - no conversion errors
- ✅ Best quality for speech recognition

### Option 2: Install FFmpeg (For Automatic Format Conversion)

**Want to upload MP3/M4A directly without manual conversion?**

Install FFmpeg once, and the app will automatically convert any format to WAV:

#### Windows Installation (Easy Method):

1. **Using Chocolatey** (if you have it):
   ```powershell
   choco install ffmpeg
   ```

2. **Manual Installation**:
   - Download from: https://www.gyan.dev/ffmpeg/builds/
   - Choose "ffmpeg-release-essentials.zip"
   - Extract the ZIP file
   - Copy `ffmpeg.exe`, `ffplay.exe`, `ffprobe.exe` from `bin` folder
   - Paste them into: `C:\Windows\System32\`
   - Or add to PATH environment variable

3. **Verify Installation**:
   ```powershell
   ffmpeg -version
   ```

#### After FFmpeg Installation:
- ✅ MP3, M4A, FLAC, OGG will work automatically
- ✅ The app will convert them to WAV behind the scenes
- ✅ No manual conversion needed

## 🎯 Current App Behavior

### With FFmpeg Installed:
1. Upload any audio format (MP3, M4A, etc.)
2. App automatically converts to WAV
3. Transcription works perfectly ✅

### Without FFmpeg:
1. Upload WAV files → Works perfectly ✅
2. Upload other formats → Shows warning, attempts direct transcription
3. If direct transcription fails → Clear error message with instructions

## 📊 Format Support Status

| Format | Without FFmpeg | With FFmpeg |
|--------|----------------|-------------|
| WAV    | ✅ Works       | ✅ Works    |
| MP3    | ⚠️ May fail    | ✅ Works    |
| M4A    | ⚠️ May fail    | ✅ Works    |
| FLAC   | ⚠️ May fail    | ✅ Works    |
| OGG    | ⚠️ May fail    | ✅ Works    |

## 🎬 Quick Test

### Test with WAV (No FFmpeg Needed):
1. Go to Text Analysis → Text-to-Speech
2. Enter text: "Hello, this is a test of speech recognition"
3. Generate speech → Download MP3
4. Convert MP3 to WAV using online converter
5. Go to Text Analysis → Speech-to-Text
6. Upload the WAV file
7. Transcribe! ✅

## 💡 Recommended Workflow

**For Maximum Compatibility:**
1. Record or get audio in any format
2. Convert to WAV using:
   - VLC Media Player (free, works offline)
   - Online converters (fast, no installation)
   - Audacity (free, open source)
3. Upload WAV to DataSense
4. Transcribe without issues! ✅

## 🔍 Troubleshooting

**Error: "FFmpeg not found"**
- Solution: Use WAV format OR install FFmpeg

**Error: "Could not read audio file"**
- Solution: File may be corrupted, try re-downloading or re-exporting

**Error: "Could not understand audio"**
- Solution: Ensure audio has clear speech, try other engine (Google/Sphinx)

## ✅ Summary

**Easiest path:** Just use WAV files - works perfectly without any setup!

**Advanced path:** Install FFmpeg once, then use any audio format forever.
