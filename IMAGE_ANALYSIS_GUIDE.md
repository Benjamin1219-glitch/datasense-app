# 🖼️ Image Analysis Guide

## Overview

The Image Analysis module provides comprehensive tools for analyzing, editing, and processing images with AI-powered features.

---

## 🚀 Features

### 1. 📊 Image Information
Get detailed metadata and statistics about your images:
- **Basic Info:** Dimensions, file size, format, color mode
- **Color Statistics:** RGB averages, brightness, contrast
- **Pixel Information:** Total pixels, unique colors, aspect ratio

### 2. 🎨 Color Analysis
Analyze color distribution and composition:
- **RGB Histograms:** Visualize red, green, and blue channel distributions
- **Dominant Colors:** Identify the top 5-10 most frequent colors
- **Color Palette:** Extract and display dominant color swatches

### 3. ✂️ Background Removal (AI-Powered)
Remove backgrounds automatically using rembg AI:
- **One-Click Removal:** Automatically detect and remove backgrounds
- **Side-by-Side Comparison:** View original vs processed image
- **PNG Export:** Download with transparent background
- **Use Cases:**
  - 📸 Product photography
  - 👤 Profile pictures
  - 🎨 Graphic design
  - 🖼️ Image compositing

### 4. 🔍 Edge Detection
Apply various edge detection algorithms:
- **Canny Edge Detection:** Adjustable thresholds for precision
- **Sobel Operator:** Gradient-based edge detection
- **Laplacian:** Second derivative edge detection
- **Prewitt:** Classic edge detection method

### 5. 🎯 Filters & Effects
Apply professional image filters:
- **Blur:** Gaussian blur with adjustable intensity
- **Sharpen:** Enhance image sharpness
- **Edge Enhance:** Make edges more prominent
- **Emboss:** Create embossed 3D effect
- **Contour:** Outline detection
- **Brightness:** Adjust image brightness (0.5x - 2x)
- **Contrast:** Modify contrast levels (0.5x - 2x)
- **Saturation:** Control color saturation (0x - 2x)
- **Grayscale:** Convert to black and white
- **Sepia:** Classic vintage photo effect

### 6. 📐 Image Transformations
Modify image geometry:
- **Rotate:** Any angle from 0-360 degrees
- **Flip Horizontal:** Mirror left-right
- **Flip Vertical:** Mirror top-bottom
- **Resize:** Scale from 10% to 200%
- **Crop:** Crop to center square

---

## 📖 How to Use

### Upload an Image

1. Select **"🖼️ Image Analysis"** from the sidebar
2. Click **"Browse files"** or drag and drop
3. Supported formats:
   - JPG/JPEG
   - PNG
   - BMP
   - GIF
   - WebP
   - TIFF

### Basic Workflow

```
1. Upload Image
   ↓
2. View original image and metadata
   ↓
3. Select analysis tab:
   - Image Info (default view)
   - Color Analysis
   - Background Remove
   - Edge Detection
   - Filters & Effects
   - Transformations
   ↓
4. Apply desired operation
   ↓
5. Download processed image
```

---

## 🎯 Use Cases

### E-commerce Product Photos
```
1. Upload product photo
2. Go to "Background Remove" tab
3. Click "Remove Background"
4. Download transparent PNG
```

### Photo Enhancement
```
1. Upload photo
2. Go to "Filters & Effects"
3. Try:
   - Increase Brightness (1.2x)
   - Increase Contrast (1.3x)
   - Sharpen
4. Download enhanced image
```

### Artistic Effects
```
1. Upload image
2. Apply combinations:
   - Sepia + Brightness (0.8x)
   - Grayscale + Contrast (1.5x)
   - Edge Enhance + Sharpen
```

### Image Analysis
```
1. Upload image
2. Check Color Analysis tab:
   - View RGB histograms
   - Extract dominant colors
   - Analyze color distribution
```

---

## 🔧 Technical Details

### Background Removal
- **Library:** rembg 2.0+
- **Model:** U2-Net (AI neural network)
- **Output:** PNG with alpha channel (transparency)
- **Processing Time:** 2-10 seconds depending on image size

### Edge Detection Algorithms

#### Canny
- **Best for:** General purpose edge detection
- **Adjustable:** Two thresholds for fine control
- **Output:** Binary edge map

#### Sobel
- **Best for:** Gradient-based edges
- **Method:** Horizontal and vertical gradients
- **Output:** Grayscale edge intensity

#### Laplacian
- **Best for:** Finding rapid intensity changes
- **Method:** Second derivative
- **Output:** Grayscale edge map

#### Prewitt
- **Best for:** Simple, fast edge detection
- **Method:** Directional filtering
- **Output:** Combined directional edges

### Image Formats

| Format | Read | Write | Transparency | Notes |
|--------|------|-------|--------------|-------|
| JPG/JPEG | ✅ | ✅ | ❌ | Best for photos |
| PNG | ✅ | ✅ | ✅ | Best for graphics |
| BMP | ✅ | ✅ | ❌ | Uncompressed |
| GIF | ✅ | ✅ | ✅ | Animation support |
| WebP | ✅ | ✅ | ✅ | Modern format |
| TIFF | ✅ | ✅ | ✅ | Professional use |

---

## 💡 Tips & Best Practices

### For Best Background Removal Results:
1. ✅ Use high-resolution images
2. ✅ Clear subject separation from background
3. ✅ Good lighting and contrast
4. ✅ Avoid transparent or reflective objects
5. ❌ Avoid very busy backgrounds

### For Edge Detection:
1. Start with Canny for best results
2. Adjust thresholds if edges are too weak or strong
3. Convert to grayscale first for color images
4. Use Sobel for directional emphasis

### For Filters:
1. Apply filters incrementally (don't overdo it)
2. Save intermediate results
3. Combine filters for creative effects
4. Use Brightness/Contrast before other filters

### Performance Tips:
1. 📏 **Large Images:** May take longer to process
2. 🔄 **Background Removal:** Most intensive operation
3. 💾 **Save Frequently:** Download processed images regularly
4. 🗑️ **Clear Images:** Use "Clear Images" button to free memory

---

## 🐛 Troubleshooting

### "rembg not installed" Error
**Solution:**
```bash
pip install rembg
```

### Background Removal Takes Too Long
**Solutions:**
1. Reduce image size before processing
2. Ensure good internet connection (for model download on first use)
3. Wait 2-10 seconds for processing

### Image Too Large Error
**Solutions:**
1. Resize image to under 4000x4000 pixels
2. Compress image file size
3. Convert to more efficient format (WebP, PNG)

### Filter Not Working
**Solutions:**
1. Check image mode (RGB vs RGBA)
2. Try converting to RGB first
3. Reload page and try again

### Edge Detection Shows Nothing
**Solutions:**
1. Adjust threshold values
2. Try different detection method
3. Increase image contrast first
4. Check if image has sufficient detail

---

## 📚 Examples

### Product Photo Workflow
```
Original Image (with background)
    ↓
Background Remove
    ↓
Brightness +20%
    ↓
Sharpen
    ↓
Download as PNG
```

### Vintage Effect
```
Original Photo
    ↓
Sepia Filter
    ↓
Brightness -10%
    ↓
Contrast +20%
    ↓
Download
```

### Technical Drawing
```
Original Image
    ↓
Grayscale
    ↓
Canny Edge Detection
    ↓
Contrast +50%
    ↓
Download
```

---

## 🔗 Related Features

- **Video Analysis:** Extract frames and analyze video content
- **Text Analysis:** OCR coming soon for text extraction from images
- **Audio Analysis:** Process audio files with waveform visualization

---

## 📊 Supported Operations Summary

| Category | Operations | AI-Powered |
|----------|------------|------------|
| **Info** | Metadata, Statistics, Color Info | ❌ |
| **Color** | Histograms, Dominant Colors | ❌ |
| **Remove BG** | Background Removal | ✅ AI |
| **Edges** | Canny, Sobel, Laplacian, Prewitt | ❌ |
| **Filters** | 10+ filters and effects | ❌ |
| **Transform** | Rotate, Flip, Resize, Crop | ❌ |

---

## 🎓 Learn More

### Recommended Reading:
1. **Image Processing Basics:** Understanding RGB, color spaces
2. **Edge Detection Theory:** How different algorithms work
3. **Background Removal AI:** U2-Net architecture
4. **Color Theory:** Dominant colors and palettes

### External Resources:
- PIL/Pillow Documentation: https://pillow.readthedocs.io/
- OpenCV Tutorials: https://docs.opencv.org/
- rembg Documentation: https://github.com/danielgatis/rembg

---

**Last Updated:** October 2025  
**Version:** 1.0  
**Status:** ✅ Fully Functional
