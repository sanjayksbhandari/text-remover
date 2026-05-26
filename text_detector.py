"""
Text Detection Module
Handles text detection using Paddle OCR or manual selection
"""

from enum import Enum
from typing import List, Tuple, Dict, Optional
import numpy as np
import cv2
from PIL import Image, ImageDraw
import warnings

warnings.filterwarnings('ignore')

class TextDetectionMethod(Enum):
    """Enum for text detection methods"""
    PADDLE = "paddle_ocr"
    MANUAL = "manual"

class TextDetector:
    """Main class for text detection and removal"""
    
    def __init__(self):
        self.ocr = None
        self._initialize_ocr()
    
    def _initialize_ocr(self):
        """Initialize Paddle OCR model"""
        try:
            from paddleocr import PaddleOCR
            print("Initializing Paddle OCR...")
            self.ocr = PaddleOCR(use_angle_cls=True, lang='en')
            print("✅ Paddle OCR initialized successfully")
        except ImportError:
            print("⚠️ PaddleOCR not available. Install with: pip install paddleocr")
            self.ocr = None
    
    def detect_text_paddle(
        self, 
        image: Image.Image,
        confidence_threshold: float = 0.5,
        dilation: int = 5
    ) -> Tuple[List[Tuple[int, int, int, int]], List[str]]:
        """
        Detect text regions using Paddle OCR
        
        Args:
            image: PIL Image object
            confidence_threshold: Minimum confidence for text detection
            dilation: Pixel dilation to expand text regions
        
        Returns:
            List of text regions (x1, y1, x2, y2) and extracted text
        """
        if self.ocr is None:
            raise RuntimeError("Paddle OCR not initialized. Install paddleocr: pip install paddleocr")
        
        # Convert PIL to OpenCV format
        image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # Run OCR
        result = self.ocr.ocr(image_cv, cls=True)
        
        regions = []
        texts = []
        
        if result and result[0]:
            for line in result[0]:
                if line:  # Check if line is not empty
                    # Extract bounding box and confidence
                    points = line[0]  # 4 corner points
                    confidence = line[1][1]  # Confidence score
                    text = line[1][0]  # Extracted text
                    
                    if confidence >= confidence_threshold:
                        # Convert points to rectangle coordinates
                        x_coords = [int(p[0]) for p in points]
                        y_coords = [int(p[1]) for p in points]
                        
                        x1, y1 = min(x_coords), min(y_coords)
                        x2, y2 = max(x_coords), max(y_coords)
                        
                        # Apply dilation
                        x1 = max(0, x1 - dilation)
                        y1 = max(0, y1 - dilation)
                        x2 = min(image.width, x2 + dilation)
                        y2 = min(image.height, y2 + dilation)
                        
                        regions.append((x1, y1, x2, y2))
                        texts.append(text)
        
        return regions, texts
    
    def detect_text_manual(
        self,
        image: Image.Image
    ) -> Tuple[List[Tuple[int, int, int, int]], List[str]]:
        """
        Manual text detection (placeholder for user input)
        
        Args:
            image: PIL Image object
        
        Returns:
            Empty lists (user will specify regions)
        """
        return [], []
    
    def remove_text_with_inpaint(
        self,
        image: Image.Image,
        regions: List[Tuple[int, int, int, int]],
        method: str = "telea"
    ) -> Image.Image:
        """
        Remove text from image using OpenCV inpainting
        
        Args:
            image: PIL Image object
            regions: List of text region coordinates
            method: "telea" or "navier_stokes"
        
        Returns:
            Cleaned PIL Image object
        """
        if not regions:
            return image
        
        # Convert to OpenCV
        image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # Create mask
        mask = np.zeros(image_cv.shape[:2], dtype=np.uint8)
        for (x1, y1, x2, y2) in regions:
            cv2.rectangle(mask, (x1, y1), (x2, y2), 255, -1)
        
        # Apply morphological operations to smooth mask
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        # Inpaint
        if method.lower() == "navier_stokes":
            inpaint_algo = cv2.INPAINT_NS
        else:
            inpaint_algo = cv2.INPAINT_TELEA
        
        result = cv2.inpaint(image_cv, mask, 3, inpaint_algo)
        
        # Convert back to PIL
        return Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    
    def remove_text_with_blur(
        self,
        image: Image.Image,
        regions: List[Tuple[int, int, int, int]],
        blur_strength: int = 15
    ) -> Image.Image:
        """
        Remove text by blurring regions (alternative method)
        
        Args:
            image: PIL Image object
            regions: List of text region coordinates
            blur_strength: Blur kernel size (odd number)
        
        Returns:
            Blurred PIL Image object
        """
        if not regions:
            return image
        
        # Ensure blur_strength is odd
        if blur_strength % 2 == 0:
            blur_strength += 1
        
        image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        for (x1, y1, x2, y2) in regions:
            # Extract region
            region = image_cv[y1:y2, x1:x2]
            
            # Apply blur
            blurred = cv2.GaussianBlur(region, (blur_strength, blur_strength), 0)
            
            # Replace region
            image_cv[y1:y2, x1:x2] = blurred
        
        return Image.fromarray(cv2.cvtColor(image_cv, cv2.COLOR_BGR2RGB))
    
    def remove_text_with_color_fill(
        self,
        image: Image.Image,
        regions: List[Tuple[int, int, int, int]],
        fill_color: Optional[Tuple[int, int, int]] = None
    ) -> Image.Image:
        """
        Remove text by filling with solid color (simple method)
        
        Args:
            image: PIL Image object
            regions: List of text region coordinates
            fill_color: RGB color tuple or None for average background color
        
        Returns:
            Filled PIL Image object
        """
        if not regions:
            return image
        
        image_copy = image.copy()
        draw = ImageDraw.Draw(image_copy)
        
        for (x1, y1, x2, y2) in regions:
            if fill_color is None:
                # Get average color from surrounding pixels
                region = np.array(image_copy.crop((x1, y1, x2, y2)))
                fill_color = tuple(np.mean(region, axis=(0, 1)).astype(int))
            
            draw.rectangle([x1, y1, x2, y2], fill=fill_color)
        
        return image_copy

# Global detector instance
_detector = None

def get_detector() -> TextDetector:
    """Get or create global detector instance"""
    global _detector
    if _detector is None:
        _detector = TextDetector()
    return _detector

def detect_text_regions(
    image: Image.Image,
    method: TextDetectionMethod = TextDetectionMethod.PADDLE,
    confidence_threshold: float = 0.5,
    dilation: int = 5
) -> Tuple[List[Tuple[int, int, int, int]], List[str]]:
    """
    Detect text regions in image
    
    Args:
        image: PIL Image object
        method: Detection method (PADDLE or MANUAL)
        confidence_threshold: Minimum confidence for detection
        dilation: Pixel dilation for region expansion
    
    Returns:
        Tuple of (regions, extracted_texts)
    """
    detector = get_detector()
    
    if method == TextDetectionMethod.PADDLE:
        return detector.detect_text_paddle(image, confidence_threshold, dilation)
    else:
        return detector.detect_text_manual(image)

def remove_text_from_image(
    image: Image.Image,
    regions: List[Tuple[int, int, int, int]],
    method: str = "inpaint"
) -> Image.Image:
    """
    Remove text from image using specified method
    
    Args:
        image: PIL Image object
        regions: List of text region coordinates
        method: "inpaint", "blur", or "fill"
    
    Returns:
        Cleaned image
    """
    detector = get_detector()
    
    if method == "inpaint":
        return detector.remove_text_with_inpaint(image, regions, method="telea")
    elif method == "blur":
        return detector.remove_text_with_blur(image, regions)
    elif method == "fill":
        return detector.remove_text_with_color_fill(image, regions)
    else:
        raise ValueError(f"Unknown method: {method}")
