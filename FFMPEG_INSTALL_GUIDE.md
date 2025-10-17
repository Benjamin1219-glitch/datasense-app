# FFmpeg Installation Guide for Windows

## Why do you need FFmpeg?
FFmpeg is required to convert audio between different formats (MP3 ↔ WAV, etc.). Without it, the app can only work with WAV files directly.

## Installation Methods

### Method 1: Download Pre-built Binary (Recommended) ⭐

1. **Download FFmpeg:**
   - Visit: https://www.gyan.dev/ffmpeg/builds/
   - Download: `ffmpeg-release-essentials.zip` (smallest, ~70MB)
   - Or use direct link: https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip

2. **Extract the ZIP file:**
   - Extract to `C:\ffmpeg` (or any location you prefer)
   - After extraction, you should see: `C:\ffmpeg\bin\ffmpeg.exe`

3. **Add FFmpeg to System PATH:**
   
   **Option A - Using GUI:**
   - Press `Win + X` and select "System"
   - Click "Advanced system settings" on the right
   - Click "Environment Variables" button
   - Under "System variables", find and select "Path"
   - Click "Edit"
   - Click "New"
   - Add: `C:\ffmpeg\bin`
   - Click "OK" on all dialogs

   **Option B - Using PowerShell (Admin):**
   ```powershell
   # Run PowerShell as Administrator
   [Environment]::SetEnvironmentVariable("Path", $env:Path + ";C:\ffmpeg\bin", "Machine")
   ```

4. **Verify Installation:**
   - Close and reopen PowerShell
   - Run: `ffmpeg -version`
   - You should see FFmpeg version information

### Method 2: Using Scoop Package Manager

1. **Install Scoop** (if not already installed):
   ```powershell
   Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
   irm get.scoop.sh | iex
   ```

2. **Install FFmpeg:**
   ```powershell
   scoop install ffmpeg
   ```

### Method 3: Using Chocolatey Package Manager

1. **Install Chocolatey** (if not already installed):
   ```powershell
   # Run PowerShell as Administrator
   Set-ExecutionPolicy Bypass -Scope Process -Force
   [System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
   iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))
   ```

2. **Install FFmpeg:**
   ```powershell
   choco install ffmpeg -y
   ```

## After Installation

1. **Restart your terminals** - Close all PowerShell/Terminal windows
2. **Restart Streamlit app** - Stop the app (Ctrl+C) and run it again:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   streamlit run app.py
   ```
3. **Test it** - Go to Text-to-Speech tab and generate audio. It should now download as WAV format!

## Verification Commands

```powershell
# Check if FFmpeg is in PATH
ffmpeg -version

# Check FFmpeg location
where.exe ffmpeg

# Test audio conversion
ffmpeg -version | Select-String "version"
```

## Troubleshooting

### "ffmpeg is not recognized"
- Make sure you added the `bin` folder to PATH (not just `C:\ffmpeg`)
- Restart your terminal after adding to PATH
- Verify PATH with: `$env:Path -split ';' | Select-String ffmpeg`

### "Access denied" errors
- Run PowerShell as Administrator when modifying system PATH
- Or use User PATH instead of System PATH (works without admin)

### Still not working?
- Try rebooting your computer after installation
- Verify the FFmpeg executable exists: `Test-Path C:\ffmpeg\bin\ffmpeg.exe`
- Check if antivirus is blocking it

## Quick Test

After installation, test FFmpeg directly:

```powershell
# Create a simple test
echo "FFmpeg test" > test.txt
ffmpeg -f lavfi -i anullsrc=r=44100:cl=mono -t 1 -q:a 9 test.mp3
```

If this creates `test.mp3`, FFmpeg is working! 🎉

## What Changes After FFmpeg Installation?

✅ **Text-to-Speech:** Downloads as WAV format (instead of MP3 fallback)
✅ **Speech-to-Text:** Can accept MP3, M4A, OGG files (auto-converts to WAV)
✅ **Test Audio Generator:** Generates compatible WAV files
✅ **Better audio compatibility:** Works with all audio formats

---

**Need Help?** If you encounter issues, check the official FFmpeg documentation: https://ffmpeg.org/documentation.html
