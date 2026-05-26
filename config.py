"""
Configuration file for Text Remover application
"""

import os
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).parent
UPLOAD_DIR = PROJECT_ROOT / "uploads"
OUTPUT_DIR = PROJECT_ROOT / "output"

# Create directories if they don't exist
UPLOAD_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# Image settings
SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.webp'}
MAX_IMAGE_SIZE = 50 * 1024 * 1024  # 50 MB
MAX_IMAGE_DIMENSION = 8000  # pixels

# OCR settings
OCR_CONFIDENCE_MIN = 0.0
OCR_CONFIDENCE_MAX = 1.0
OCR_CONFIDENCE_DEFAULT = 0.5

# Text region settings
DILATION_MIN = 0
DILATION_MAX = 50
DILATION_DEFAULT = 5

# Inpainting settings
INPAINT_RADIUS = 3  # Pixel radius for inpainting
INPAINT_METHODS = ["telea", "navier_stokes"]
INPAINT_DEFAULT = "telea"

# Removal methods
REMOVAL_METHODS = {
    "inpaint": "OpenCV Inpainting",
    "blur": "Gaussian Blur",
    "fill": "Color Fill"
}
REMOVAL_DEFAULT = "inpaint"

# Blur settings
BLUR_STRENGTH_MIN = 3
BLUR_STRENGTH_MAX = 51
BLUR_STRENGTH_DEFAULT = 15

# UI settings
STREAMLIT_CONFIG = {
    "page_title": "Text Remover",
    "page_icon": "🖼️",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Performance settings
NUM_WORKERS = 1
TIMEOUT = 300  # seconds

# Feature flags
ENABLE_BATCH_PROCESSING = False
ENABLE_API_MODE = False
ENABLE_ADVANCED_SETTINGS = True

# Cache settings
CACHE_ENABLED = True
CACHE_TTL = 3600  # seconds

# Security
ALLOW_FILE_UPLOAD = True
ALLOW_DOWNLOAD = True
VALIDATE_UPLOADS = True

# Paddle OCR settings
PADDLE_OCR_LANG = "en"
PADDLE_OCR_USE_ANGLE_CLS = True
PADDLE_OCR_ENABLE_GPU = False

# Color settings
DEFAULT_FILL_COLOR = None  # None means auto-detect background color
COLOR_DETECTION_METHOD = "mean"  # "mean" or "median"

# Advanced processing
MORPHOLOGICAL_KERNEL_SIZE = 5
MORPHOLOGICAL_OPERATIONS = True

# Export settings
EXPORT_FORMATS = ["PNG", "JPEG", "WebP"]
EXPORT_QUALITY = 95  # JPEG quality 0-100
EXPORT_DEFAULT = "PNG"

def get_config():
    """Get configuration dictionary"""
    return {
        'upload_dir': str(UPLOAD_DIR),
        'output_dir': str(OUTPUT_DIR),
        'supported_formats': SUPPORTED_FORMATS,
        'max_image_size': MAX_IMAGE_SIZE,
        'ocr_confidence_default': OCR_CONFIDENCE_DEFAULT,
        'dilation_default': DILATION_DEFAULT,
        'inpaint_default': INPAINT_DEFAULT,
        'removal_default': REMOVAL_DEFAULT,
    }

def get_env(key: str, default=None):
    """Get environment variable with default"""
    return os.getenv(key, default)
