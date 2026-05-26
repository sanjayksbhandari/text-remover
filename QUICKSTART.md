# Text Remover - Quick Start Guide

## 🚀 Quick Start (5 Minutes)

### 1. Installation
```bash
# Navigate to project directory
cd text-remover

# Install dependencies
pip install -r requirements.txt
```

### 2. Run Application
```bash
streamlit run app.py
```

### 3. Access Browser
Application will open at: http://localhost:8501

---

## 📋 Features Overview

### Main Capabilities
✅ **Automatic Text Detection** - Uses Paddle OCR
✅ **Manual Region Selection** - Choose custom areas
✅ **Multiple Removal Methods** - Inpaint, Blur, Fill
✅ **Adjustable Settings** - Fine-tune detection
✅ **Download Results** - Export cleaned images

### Supported Formats
- **Input**: JPG, JPEG, PNG, WebP
- **Output**: PNG (recommended for quality)

---

## 🎯 Step-by-Step Usage

### Step 1: Upload Image
1. Click "Browse files" button
2. Select image with text
3. Image will load and process automatically

### Step 2: Configure Settings (Optional)
**Left Sidebar Menu:**
- **Detection Method**: Choose Paddle OCR or Manual
- **Inpainting Method**: Choose Telea (fast) or Navier-Stokes (quality)
- **Confidence Threshold**: 0.0-1.0 (higher = stricter detection)
- **Text Region Dilation**: 0-20 (expand detected regions)

### Step 3: Review Detection
- View extracted text in text area
- Check number of detected regions
- Verify accuracy before processing

### Step 4: Remove Text
1. Click "Remove Text from Image" button
2. Wait for processing (usually 5-30 seconds)
3. View result in right panel

### Step 5: Download
1. Click "Download Cleaned Image (PNG)"
2. Image saved to downloads folder
3. Ready to use!

---

## 🛠️ Command-Line Usage

### Basic Command
```bash
python cli_tool.py --input image.jpg --output clean.png
```

### View Image Info
```bash
python cli_tool.py --info --input image.jpg
```

### With Custom Settings
```bash
python cli_tool.py \
  --input image.jpg \
  --output clean.png \
  --method paddle \
  --removal-method inpaint \
  --confidence 0.6 \
  --dilation 8
```

### Batch Processing (Multiple Images)
```bash
for f in *.jpg; do
  python cli_tool.py --input "$f" --output "clean_$f"
done
```

---

## ⚙️ Settings Explained

### Detection Methods
| Method | Speed | Accuracy | Best For |
|--------|-------|----------|----------|
| **Paddle OCR** | Medium | High | General use, automatic detection |
| **Manual** | Variable | Perfect | Special cases, fine control |

### Inpainting Methods
| Method | Speed | Quality | Best For |
|--------|-------|---------|----------|
| **Telea** | Fast | Good | Simple backgrounds, quick processing |
| **Navier-Stokes** | Slow | Excellent | Complex backgrounds, final results |

### Confidence Threshold
- **0.0**: Very lenient (may detect non-text)
- **0.5**: Balanced (recommended default)
- **0.9**: Very strict (may miss text)

### Text Region Dilation
- **0**: Exact region only
- **5**: Small padding (default)
- **10-20**: Large padding for larger text

---

## 📝 Example Scenarios

### Scenario 1: Remove Watermark
1. Upload image with watermark
2. Keep Paddle OCR method
3. Set confidence to 0.4 (detect small text)
4. Set dilation to 8 (expand regions more)
5. Use Telea for fast results
6. Download cleaned image

### Scenario 2: Remove Multiple Text Blocks
1. Upload image
2. Use Paddle OCR
3. Default settings work well
4. Review detected regions
5. Use Navier-Stokes for best quality
6. Download result

### Scenario 3: Batch Process Screenshots
```bash
python cli_tool.py --input screenshot.png --output clean_screenshot.png
```

---

## 🐛 Troubleshooting

### Issue: "No text detected"
**Solution:**
- Lower confidence threshold (try 0.3)
- Increase dilation (try 10)
- Ensure text is clear and visible
- Try different image format (PNG instead of JPG)

### Issue: "Application is slow"
**Solution:**
- Use Telea instead of Navier-Stokes
- Reduce image size
- Close other applications
- Use CLI tool for batch processing

### Issue: "Paddle OCR downloading models"
**Solution:**
- First run downloads models (~300MB)
- Wait 2-5 minutes (usually one-time only)
- Keep internet connection active
- Models cached for future use

### Issue: "Memory error with large image"
**Solution:**
- Resize image to smaller dimensions
- Use CLI tool with smaller images
- Increase system RAM
- Process one image at a time

### Issue: "Results not good enough"
**Solution:**
- Try Navier-Stokes instead of Telea
- Adjust confidence threshold
- Use manual selection for precise control
- Adjust dilation for better coverage

---

## 📊 Performance Tips

### For Best Quality
```bash
# Use Navier-Stokes, high dilation
python cli_tool.py \
  --input image.jpg \
  --output result.png \
  --removal-method inpaint \
  --dilation 10
```

### For Speed
```bash
# Use Telea, lower dilation
streamlit run app.py  # Select Telea in UI
```

### For Batch Processing
```bash
# Process all JPGs in folder
for f in *.jpg; do
  python cli_tool.py -i "$f" -o "clean_$f" -m paddle
done
```

---

## 💡 Tips & Tricks

1. **Pre-process Images**
   - Adjust brightness/contrast first
   - Use high-resolution images
   - Ensure text is sharp and clear

2. **Text Detection**
   - Lower confidence for light/small text
   - Increase dilation for better coverage
   - Review extracted text before processing

3. **Text Removal**
   - Telea faster for simple backgrounds
   - Navier-Stokes better for complex patterns
   - Blur for quick, simple removal

4. **Batch Processing**
   - Use CLI for multiple images
   - Process smaller batches for consistency
   - Save settings for repeated use

---

## 🔧 Advanced Usage

### Python Script Integration
```python
from PIL import Image
from text_detector import detect_text_regions, remove_text_from_image

# Load image
image = Image.open('image.jpg')

# Detect text
regions, texts = detect_text_regions(
    image,
    confidence_threshold=0.5,
    dilation=5
)

# Remove text
cleaned = remove_text_from_image(image, regions, method='inpaint')

# Save result
cleaned.save('clean_image.png')
```

### Using Image Utilities
```python
from image_utils import ImageProcessor

# Enhance before processing
image = Image.open('image.jpg')
enhanced = ImageProcessor.enhance_contrast(image, factor=1.5)

# Process...
# Compare results
stats = ImageProcessor.get_image_stats(enhanced)
```

---

## 📚 Additional Resources

- **Full Documentation**: See README.md
- **Installation Guide**: See INSTALLATION.md
- **Configuration**: See config.py
- **Advanced Features**: See image_utils.py

---

## 🎓 Learning Path

1. ✅ Run basic example (5 min)
2. ✅ Try different settings (10 min)
3. ✅ Process your own images (varies)
4. ✅ Explore CLI tool (5 min)
5. ✅ Try batch processing (10 min)
6. ✅ Advanced: Integrate into script (optional)

---

## ❓ FAQ

**Q: What image formats are supported?**
A: JPG, JPEG, PNG, WebP. Output is PNG.

**Q: Is GPU acceleration available?**
A: Yes, but CPU works fine. GPU setup is optional.

**Q: Can I use it for batch processing?**
A: Yes, use CLI tool for multiple images.

**Q: How accurate is text detection?**
A: 85-95% depending on image quality and settings.

**Q: Can I remove handwritten text?**
A: May work, but OCR designed for printed text.

**Q: Is my data private?**
A: Yes, all processing is local. Nothing uploaded.

---

## 🚀 Next Steps

1. Run: `streamlit run app.py`
2. Upload your first image
3. Experiment with settings
4. Download cleaned image
5. Try CLI tool for batch work
6. Integrate into your workflow!

---

**Happy Text Removing! 🎉**

For issues or suggestions, refer to README.md or check installation logs.
