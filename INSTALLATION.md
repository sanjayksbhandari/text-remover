# Installation Guide

## System Requirements

- **Python**: 3.8 or higher
- **OS**: Windows, macOS, or Linux
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk Space**: 2GB free space (for Paddle OCR models)
- **GPU**: Optional (CUDA compatible GPU for faster processing)

## Installation Steps

### 1. Install Python

If not already installed, download from [python.org](https://www.python.org/downloads/)

**Verify installation:**
```bash
python --version
pip --version
```

### 2. Clone/Download Project

```bash
cd /path/to/text-remover
```

### 3. Create Virtual Environment (Recommended)

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**This will install:**
- streamlit==1.28.1
- Pillow==10.1.0
- opencv-python==4.8.1.78
- pytesseract==0.3.10
- numpy==1.24.3
- paddleocr==2.7.0.3
- scipy==1.11.4

### 5. First Run (Model Download)

```bash
streamlit run app.py
```

**On first run:**
- Paddle OCR will download language models (~300MB)
- This may take 2-5 minutes
- Models are cached for future use
- Internet connection required for first run

### 6. Access Application

Browser will open automatically at `http://localhost:8501`

If not, manually visit: http://localhost:8501

## Platform-Specific Installation

### macOS

```bash
# Install Homebrew if not installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3
brew install python3

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

### Windows

```bash
# Using Command Prompt (cmd.exe)
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

### Linux (Ubuntu/Debian)

```bash
# Install Python and dependencies
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

### Linux (CentOS/RHEL)

```bash
# Install Python
sudo yum install python3 python3-pip python3-devel

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

## Troubleshooting

### Issue: "pip: command not found"

**Solution:**
```bash
# Use python -m pip instead
python -m pip install -r requirements.txt
```

### Issue: "No module named 'paddleocr'"

**Solution:**
```bash
pip install paddleocr --upgrade
```

### Issue: "Cannot find OpenCV"

**Solution:**
```bash
pip install opencv-python --upgrade
```

### Issue: "ModuleNotFoundError: No module named 'streamlit'"

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Then install
pip install streamlit
```

### Issue: "CUDA errors" (GPU-related)

**Solution:** Use CPU-only version:
```bash
pip uninstall paddleocr
pip install paddleocr --no-deps
```

### Issue: "Memory Error" with large images

**Solution:**
1. Use smaller images
2. Close other applications
3. Increase system RAM
4. Use command-line tool for batch processing

### Issue: "PermissionError on Windows"

**Solution:** Run Command Prompt as Administrator

### Issue: Models downloading is slow

**Solution:**
1. Check internet connection
2. Paddle OCR will cache models after download
3. Subsequent runs will be much faster

## Verification

After installation, verify everything works:

```bash
# Test import
python -c "import streamlit; import paddleocr; import cv2; print('✅ All modules imported successfully')"

# Run application
streamlit run app.py

# Test CLI tool
python cli_tool.py --info --input sample_image.jpg
```

## GPU Acceleration (Optional)

For faster processing with NVIDIA GPU:

```bash
# Install CUDA toolkit (refer to NVIDIA docs)
# Then install GPU version of packages

pip install paddlepaddle-gpu
pip install paddleocr --no-deps
pip install opencv-python

# Verify GPU is available
python -c "import paddle; print(paddle.device.get_device())"
```

## Update/Upgrade

To update packages later:

```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Upgrade all packages
pip install --upgrade -r requirements.txt
```

## Uninstallation

To completely remove the application:

```bash
# Deactivate virtual environment
deactivate

# Remove virtual environment
rm -rf venv  # macOS/Linux
# or
rmdir /s /q venv  # Windows

# Remove project directory if needed
rm -rf /path/to/text-remover
```

## Environment Variables (Optional)

Create `.env` file in project root:

```bash
# OCR settings
PADDLE_OCR_LANG=en
PADDLE_OCR_USE_GPU=False

# Performance
NUM_WORKERS=1
CACHE_ENABLED=True

# Logging
LOG_LEVEL=INFO
```

## Production Deployment

### Using Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY . .

RUN pip install -r requirements.txt

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:
```bash
docker build -t text-remover .
docker run -p 8501:8501 text-remover
```

### Using Streamlit Cloud

1. Push code to GitHub
2. Go to [streamlit.io/cloud](https://streamlit.io/cloud)
3. Create new app
4. Connect GitHub repository
5. Select app file (`app.py`)
6. Deploy

## Support

For issues:
1. Check Python version: `python --version`
2. Verify all dependencies: `pip list`
3. Check logs in terminal output
4. Refer to README.md for common solutions

## Next Steps

After successful installation:
1. Read README.md for usage instructions
2. Try with sample images
3. Explore settings in the UI
4. Check cli_tool.py for batch processing
