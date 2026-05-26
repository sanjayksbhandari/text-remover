"""
Advanced image processing utilities
Provides additional image manipulation and analysis functions
"""

import numpy as np
import cv2
from PIL import Image
from typing import List, Tuple, Optional
import warnings

warnings.filterwarnings('ignore')

class ImageProcessor:
    """Advanced image processing utilities"""
    
    @staticmethod
    def resize_image(
        image: Image.Image,
        max_dimension: int = 2000
    ) -> Image.Image:
        """
        Resize image if it exceeds max dimension
        
        Args:
            image: PIL Image
            max_dimension: Maximum width or height
        
        Returns:
            Resized PIL Image
        """
        width, height = image.size
        max_size = max(width, height)
        
        if max_size > max_dimension:
            scale = max_dimension / max_size
            new_size = (int(width * scale), int(height * scale))
            return image.resize(new_size, Image.Resampling.LANCZOS)
        
        return image
    
    @staticmethod
    def enhance_contrast(
        image: Image.Image,
        factor: float = 1.5
    ) -> Image.Image:
        """
        Enhance image contrast for better text visibility
        
        Args:
            image: PIL Image
            factor: Contrast enhancement factor (>1 increases contrast)
        
        Returns:
            Enhanced PIL Image
        """
        from PIL import ImageEnhance
        enhancer = ImageEnhance.Contrast(image)
        return enhancer.enhance(factor)
    
    @staticmethod
    def enhance_brightness(
        image: Image.Image,
        factor: float = 1.1
    ) -> Image.Image:
        """
        Enhance image brightness
        
        Args:
            image: PIL Image
            factor: Brightness enhancement factor (>1 increases brightness)
        
        Returns:
            Enhanced PIL Image
        """
        from PIL import ImageEnhance
        enhancer = ImageEnhance.Brightness(image)
        return enhancer.enhance(factor)
    
    @staticmethod
    def convert_to_grayscale(image: Image.Image) -> Image.Image:
        """Convert image to grayscale"""
        return image.convert('L')
    
    @staticmethod
    def get_background_color(
        image: Image.Image,
        region: Optional[Tuple[int, int, int, int]] = None,
        method: str = "mean"
    ) -> Tuple[int, int, int]:
        """
        Get background color from image or region
        
        Args:
            image: PIL Image
            region: Optional crop region (x1, y1, x2, y2)
            method: "mean" or "median"
        
        Returns:
            RGB color tuple
        """
        if region:
            img_crop = image.crop(region)
        else:
            img_crop = image
        
        img_array = np.array(img_crop)
        
        if method == "median":
            color = tuple(np.median(img_array.reshape(-1, 3), axis=0).astype(int))
        else:  # mean
            color = tuple(np.mean(img_array.reshape(-1, 3), axis=0).astype(int))
        
        return color
    
    @staticmethod
    def apply_bilateral_filter(
        image: Image.Image,
        diameter: int = 9,
        sigma_color: int = 75,
        sigma_space: int = 75
    ) -> Image.Image:
        """
        Apply bilateral filter (edge-preserving smoothing)
        
        Args:
            image: PIL Image
            diameter: Diameter of pixel neighborhood
            sigma_color: Filter sigma in the color space
            sigma_space: Filter sigma in the coordinate space
        
        Returns:
            Filtered PIL Image
        """
        img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        filtered = cv2.bilateralFilter(img_cv, diameter, sigma_color, sigma_space)
        return Image.fromarray(cv2.cvtColor(filtered, cv2.COLOR_BGR2RGB))
    
    @staticmethod
    def apply_canny_edge_detection(
        image: Image.Image,
        threshold1: int = 100,
        threshold2: int = 200
    ) -> Image.Image:
        """
        Apply Canny edge detection
        
        Args:
            image: PIL Image
            threshold1: Lower threshold
            threshold2: Upper threshold
        
        Returns:
            Edge-detected PIL Image
        """
        img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, threshold1, threshold2)
        return Image.fromarray(edges)
    
    @staticmethod
    def apply_morphological_operation(
        image: Image.Image,
        operation: str = "close",
        kernel_size: int = 5
    ) -> Image.Image:
        """
        Apply morphological operations
        
        Args:
            image: PIL Image
            operation: "open", "close", "dilate", or "erode"
            kernel_size: Kernel size for operation
        
        Returns:
            Processed PIL Image
        """
        img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel_size, kernel_size))
        
        if operation == "close":
            result = cv2.morphologyEx(img_cv, cv2.MORPH_CLOSE, kernel)
        elif operation == "open":
            result = cv2.morphologyEx(img_cv, cv2.MORPH_OPEN, kernel)
        elif operation == "dilate":
            result = cv2.dilate(img_cv, kernel, iterations=1)
        elif operation == "erode":
            result = cv2.erode(img_cv, kernel, iterations=1)
        else:
            raise ValueError(f"Unknown operation: {operation}")
        
        return Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    
    @staticmethod
    def compare_images(
        image1: Image.Image,
        image2: Image.Image
    ) -> dict:
        """
        Compare two images
        
        Args:
            image1: First PIL Image
            image2: Second PIL Image
        
        Returns:
            Dictionary with comparison metrics
        """
        # Ensure same size
        if image1.size != image2.size:
            image2 = image2.resize(image1.size)
        
        img1_array = np.array(image1)
        img2_array = np.array(image2)
        
        # Mean Squared Error
        mse = np.mean((img1_array - img2_array) ** 2)
        
        # Structural Similarity Index
        from skimage.metrics import structural_similarity as ssim
        
        # Convert to grayscale for SSIM
        gray1 = cv2.cvtColor(np.array(image1), cv2.COLOR_RGB2GRAY)
        gray2 = cv2.cvtColor(np.array(image2), cv2.COLOR_RGB2GRAY)
        
        similarity = ssim(gray1, gray2)
        
        return {
            "mse": float(mse),
            "similarity": float(similarity),
            "quality_match": "High" if similarity > 0.8 else "Medium" if similarity > 0.6 else "Low"
        }
    
    @staticmethod
    def create_mask_from_regions(
        image_size: Tuple[int, int],
        regions: List[Tuple[int, int, int, int]],
        dilation: int = 0,
        blur: bool = False
    ) -> Image.Image:
        """
        Create binary mask from regions
        
        Args:
            image_size: (width, height) of image
            regions: List of regions (x1, y1, x2, y2)
            dilation: Amount to dilate regions
            blur: Apply Gaussian blur to mask
        
        Returns:
            Binary mask as PIL Image
        """
        mask = Image.new('L', image_size, 0)
        for (x1, y1, x2, y2) in regions:
            # Dilate region
            x1 = max(0, x1 - dilation)
            y1 = max(0, y1 - dilation)
            x2 = min(image_size[0], x2 + dilation)
            y2 = min(image_size[1], y2 + dilation)
            
            # Draw rectangle on mask
            for x in range(x1, x2):
                for y in range(y1, y2):
                    mask.putpixel((x, y), 255)
        
        # Apply blur if requested
        if blur:
            mask = mask.filter(Image.Resampling.BILINEAR)
        
        return mask
    
    @staticmethod
    def visualize_regions(
        image: Image.Image,
        regions: List[Tuple[int, int, int, int]],
        color: Tuple[int, int, int] = (255, 0, 0),
        thickness: int = 2
    ) -> Image.Image:
        """
        Draw boxes around regions on image
        
        Args:
            image: PIL Image
            regions: List of regions (x1, y1, x2, y2)
            color: RGB color for boxes
            thickness: Line thickness
        
        Returns:
            Image with drawn regions
        """
        from PIL import ImageDraw
        
        image_copy = image.copy()
        draw = ImageDraw.Draw(image_copy)
        
        for (x1, y1, x2, y2) in regions:
            draw.rectangle([x1, y1, x2, y2], outline=color, width=thickness)
        
        return image_copy
    
    @staticmethod
    def batch_process(
        image_paths: List[str],
        processor_func,
        output_dir: str = "output",
        **kwargs
    ) -> List[str]:
        """
        Batch process multiple images
        
        Args:
            image_paths: List of image file paths
            processor_func: Function to apply to each image
            output_dir: Directory to save processed images
            **kwargs: Additional arguments for processor function
        
        Returns:
            List of output file paths
        """
        from pathlib import Path
        
        output_dir = Path(output_dir)
        output_dir.mkdir(exist_ok=True)
        
        results = []
        for i, img_path in enumerate(image_paths, 1):
            try:
                print(f"Processing {i}/{len(image_paths)}: {img_path}")
                image = Image.open(img_path).convert("RGB")
                processed = processor_func(image, **kwargs)
                
                output_path = output_dir / f"processed_{Path(img_path).name}"
                processed.save(output_path)
                results.append(str(output_path))
                print(f"  ✅ Saved to {output_path}")
            
            except Exception as e:
                print(f"  ❌ Error: {str(e)}")
        
        return results


class AdvancedInpainting:
    """Advanced inpainting techniques"""
    
    @staticmethod
    def context_aware_inpaint(
        image: Image.Image,
        mask: Image.Image,
        patch_size: int = 5
    ) -> Image.Image:
        """
        Context-aware inpainting using patch-based approach
        
        Args:
            image: PIL Image to inpaint
            mask: Binary mask (white = region to inpaint)
            patch_size: Size of patches for analysis
        
        Returns:
            Inpainted PIL Image
        """
        img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        mask_cv = cv2.cvtColor(np.array(mask), cv2.COLOR_RGB2GRAY)
        
        # Use Telea inpainting as baseline
        result = cv2.inpaint(img_cv, mask_cv, 3, cv2.INPAINT_TELEA)
        
        return Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    
    @staticmethod
    def multi_scale_inpaint(
        image: Image.Image,
        regions: List[Tuple[int, int, int, int]],
        num_scales: int = 3
    ) -> Image.Image:
        """
        Multi-scale inpainting for better results
        
        Args:
            image: PIL Image
            regions: List of regions to inpaint
            num_scales: Number of scales for multi-scale processing
        
        Returns:
            Inpainted PIL Image
        """
        img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # Create mask
        mask = np.zeros(img_cv.shape[:2], dtype=np.uint8)
        for (x1, y1, x2, y2) in regions:
            cv2.rectangle(mask, (x1, y1), (x2, y2), 255, -1)
        
        # Multi-scale inpainting
        result = img_cv.copy()
        for scale in range(num_scales):
            scale_factor = 2 ** scale
            if scale > 0:
                scaled_img = cv2.resize(result, None, fx=1/scale_factor, fy=1/scale_factor)
                scaled_mask = cv2.resize(mask, None, fx=1/scale_factor, fy=1/scale_factor)
            else:
                scaled_img = result
                scaled_mask = mask
            
            result = cv2.inpaint(scaled_img, scaled_mask, 3, cv2.INPAINT_NS)
            
            if scale < num_scales - 1:
                result = cv2.resize(result, (img_cv.shape[1], img_cv.shape[0]))
        
        return Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))


# Utility functions
def get_image_stats(image: Image.Image) -> dict:
    """Get image statistics"""
    img_array = np.array(image)
    
    return {
        "size": image.size,
        "mode": image.mode,
        "mean": tuple(np.mean(img_array, axis=(0, 1)).astype(int)),
        "std": tuple(np.std(img_array, axis=(0, 1)).astype(int)),
        "min": tuple(np.min(img_array, axis=(0, 1)).astype(int)),
        "max": tuple(np.max(img_array, axis=(0, 1)).astype(int)),
    }

def validate_image(image_path: str) -> Tuple[bool, str]:
    """
    Validate image file
    
    Returns:
        Tuple of (is_valid, message)
    """
    try:
        img = Image.open(image_path)
        img.verify()
        
        # Check format
        img = Image.open(image_path)  # Need to reopen after verify
        if img.format not in ['JPEG', 'PNG', 'WEBP']:
            return False, f"Unsupported format: {img.format}"
        
        # Check size
        if img.size[0] < 10 or img.size[1] < 10:
            return False, "Image too small"
        
        return True, "Valid image"
    
    except Exception as e:
        return False, str(e)
