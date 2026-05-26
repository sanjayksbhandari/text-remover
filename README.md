# Text Remover from Images

A Streamlit-based web application that automatically detects and removes text from images using advanced OCR and image inpainting techniques.

## Features

✨ **Automatic Text Detection**: Uses Paddle OCR to detect text regions
- **Manual Selection**: Option to manually specify text regions
- **Multiple Removal Methods**: 
  - OpenCV Inpainting (Telea & Navier-Stokes)
  - Gaussian Blur
  - Color Fill
- **Adjustable Parameters**:
  - Confidence threshold for OCR detection
  - Region dilation control
  - Multiple inpainting algorithms
- **Easy Download**: Export cleaned images in multiple formats

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Create Project
```bash
cd text-remover
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## Usage

### Basic Workflow

1. **Upload Image**
   - Click "Browse files" to upload an image (JPG, PNG, WebP)
   - Supported formats: JPEG, PNG, WebP

2. **Configure Settings**
   - Choose detection method:
     - **Paddle OCR**: Automatic text detection (more accurate)
     - **Manual Selection**: Manually specify regions
   - Adjust OCR confidence threshold (0.0-1.0)
   - Set text region dilation (0-20 pixels)
   - Choose inpainting method:
     - **Telea**: Faster, good for simple images
     - **Navier-Stokes**: Slower, better quality results

3. **Review Detection**
   - View detected text in the "Extracted Text" panel
   - See number of detected regions
   - Verify regions are correctly identified

4. **Process Image**
   - Click "Remove Text from Image" button
   - Wait for processing to complete
   - View result in right panel

5. **Download Result**
   - Click "Download Cleaned Image (PNG)" button
   - Save to your computer

## Project Structure

```
text-remover/
├── app.py                    # Main Streamlit application
├── text_detector.py         # Text detection and removal module
├── requirements.txt         # Python dependencies
├── README.md               # This file
└── .gitignore             # Git ignore patterns
```

## How It Works

### Text Detection Phase
1. **Paddle OCR**: Advanced deep learning model detects text regions with confidence scores
2. **Filtering**: Only regions above confidence threshold are selected
3. **Dilation**: Regions are expanded by specified pixels to ensure complete coverage

### Text Removal Phase
- **Inpainting**: Uses OpenCV's advanced inpainting algorithms
  - Telea: Fast, suitable for smaller regions
  - Navier-Stokes: High quality, suitable for complex backgrounds
- **Mask Creation**: Binary mask created from detected regions
- **Morphological Operations**: Smoothing and closing operations
- **Reconstruction**: Image inpainting reconstructs missing areas

## Configuration

### Environment Variables (Optional)
Create `.env` file for configuration:
```
PADDLE_OCR_LANG=en
INPAINT_METHOD=telea
```

### Advanced Settings (in app.py)

Modify these constants in `app.py` for customization:
```python
# Inpainting parameters
INPAINT_RADIUS = 3  # Pixel radius for inpainting
KERNEL_SIZE = 5     # Morphological kernel size

# OCR parameters
MAX_CONFIDENCE = 1.0
MIN_CONFIDENCE = 0.0
```

## Troubleshooting

### "Paddle OCR not available" Error
```bash
pip install paddleocr
```

### "No text regions detected"
- Try lowering the confidence threshold
- Ensure image has clear, readable text
- Try manual selection method

### Slow Performance
- Reduce image resolution
- Use Telea inpainting method (faster)
- Reduce dilation factor

### Memory Issues
- Process smaller images
- Close other applications
- Increase system RAM allocation

## Performance Tips

1. **For Best Results**:
   - Use clear, high-resolution images
   - Ensure text is distinguishable from background
   - Use Navier-Stokes for complex backgrounds

2. **For Speed**:
   - Use lower resolution images
   - Use Telea inpainting method
   - Reduce dilation factor

3. **For Batch Processing**:
   - Consider command-line version for automation
   - Process multiple images sequentially

## Supported Formats

**Input**: JPG, JPEG, PNG, WebP
**Output**: PNG (recommended for quality)

## Dependencies

- **streamlit**: Web UI framework
- **Pillow**: Image processing
- **OpenCV (cv2)**: Image inpainting
- **PaddleOCR**: Text detection
- **NumPy**: Numerical operations
- **SciPy**: Scientific computing

## Limitations

- Works best with clear, readable text
- Complex backgrounds may affect quality
- Very large images (>4000x4000) may be slow
- Asian language support depends on Paddle OCR model

## Future Enhancements

- [ ] Batch processing mode
- [ ] Multiple language support
- [ ] Custom model training
- [ ] Real-time preview
- [ ] Advanced masking tools
- [ ] API endpoint for integration
- [ ] Docker containerization

## License

This project is open-source and available for personal and commercial use.

## Support & Issues

For issues, improvements, or feature requests:
1. Check existing issues
2. Provide detailed error messages
3. Include sample image (if possible)
4. Specify Python version and OS

## Author

Created as a utility tool for removing text from images efficiently.

## Changelog

### v1.0 (Initial Release)
- Basic text detection using Paddle OCR
- Multiple removal methods (inpaint, blur, fill)
- Streamlit UI
- Export functionality
