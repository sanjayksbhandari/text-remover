"""
Command-line tool for batch text removal from images
Usage: python cli_tool.py --input image.jpg --output clean_image.png
"""

import argparse
import sys
from pathlib import Path
from PIL import Image
import json
from text_detector import get_detector, TextDetectionMethod

def process_image(
    input_path: str,
    output_path: str,
    method: str = "paddle",
    removal_method: str = "inpaint",
    confidence: float = 0.5,
    dilation: int = 5,
    verbose: bool = True
) -> bool:
    """
    Process single image to remove text
    
    Args:
        input_path: Path to input image
        output_path: Path to save output image
        method: Detection method ("paddle" or "manual")
        removal_method: Removal method ("inpaint", "blur", or "fill")
        confidence: OCR confidence threshold
        dilation: Region dilation in pixels
        verbose: Print progress messages
    
    Returns:
        True if successful, False otherwise
    """
    try:
        # Validate input
        input_file = Path(input_path)
        if not input_file.exists():
            print(f"❌ Input file not found: {input_path}")
            return False
        
        if verbose:
            print(f"📂 Reading image: {input_path}")
        
        # Load image
        image = Image.open(input_file).convert("RGB")
        
        # Detect text
        if verbose:
            print(f"🔍 Detecting text regions (method: {method})...")
        
        detector = get_detector()
        
        if method.lower() == "paddle":
            regions, texts = detector.detect_text_paddle(
                image,
                confidence_threshold=confidence,
                dilation=dilation
            )
        else:
            regions, texts = detector.detect_text_manual(image)
        
        if verbose:
            print(f"✅ Found {len(regions)} text region(s)")
            if texts:
                print(f"📝 Extracted text: {', '.join(texts[:3])}{'...' if len(texts) > 3 else ''}")
        
        # Remove text
        if regions:
            if verbose:
                print(f"🔧 Removing text (method: {removal_method})...")
            
            if removal_method == "inpaint":
                result = detector.remove_text_with_inpaint(image, regions, method="telea")
            elif removal_method == "blur":
                result = detector.remove_text_with_blur(image, regions)
            elif removal_method == "fill":
                result = detector.remove_text_with_color_fill(image, regions)
            else:
                print(f"❌ Unknown removal method: {removal_method}")
                return False
        else:
            if verbose:
                print("ℹ️ No text regions detected, saving original image")
            result = image
        
        # Save result
        if verbose:
            print(f"💾 Saving result to: {output_path}")
        
        result.save(output_path)
        
        if verbose:
            print(f"✅ Success! Image saved to {output_path}")
        
        return True
    
    except Exception as e:
        print(f"❌ Error processing image: {str(e)}")
        return False

def main():
    """Command-line interface"""
    parser = argparse.ArgumentParser(
        description="Remove text from images using OCR and inpainting",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage
  python cli_tool.py --input image.jpg --output clean.png
  
  # With custom settings
  python cli_tool.py --input image.jpg --output clean.png \\
    --method paddle --removal-method inpaint --confidence 0.6 --dilation 8
  
  # Batch process (using shell)
  for f in *.jpg; do
    python cli_tool.py --input "$f" --output "clean_$f" --method paddle
  done
        """
    )
    
    # Required arguments
    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Input image path"
    )
    parser.add_argument(
        "--output", "-o",
        required=True,
        help="Output image path"
    )
    
    # Optional arguments
    parser.add_argument(
        "--method", "-m",
        choices=["paddle", "manual"],
        default="paddle",
        help="Text detection method (default: paddle)"
    )
    parser.add_argument(
        "--removal-method",
        choices=["inpaint", "blur", "fill"],
        default="inpaint",
        help="Text removal method (default: inpaint)"
    )
    parser.add_argument(
        "--confidence", "-c",
        type=float,
        default=0.5,
        help="OCR confidence threshold 0.0-1.0 (default: 0.5)"
    )
    parser.add_argument(
        "--dilation", "-d",
        type=int,
        default=5,
        help="Text region dilation in pixels (default: 5)"
    )
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Suppress output messages"
    )
    parser.add_argument(
        "--info",
        action="store_true",
        help="Show image info and detected text without processing"
    )
    
    args = parser.parse_args()
    
    # Validate confidence
    if not 0.0 <= args.confidence <= 1.0:
        parser.error("Confidence must be between 0.0 and 1.0")
    
    # Validate dilation
    if args.dilation < 0:
        parser.error("Dilation must be non-negative")
    
    # Info mode
    if args.info:
        try:
            image = Image.open(args.input).convert("RGB")
            print(f"Image: {args.input}")
            print(f"Size: {image.size[0]}x{image.size[1]} pixels")
            print(f"Format: {image.format}")
            
            detector = get_detector()
            regions, texts = detector.detect_text_paddle(
                image,
                confidence_threshold=args.confidence,
                dilation=args.dilation
            )
            
            print(f"Detected regions: {len(regions)}")
            if texts:
                print("Extracted text:")
                for i, text in enumerate(texts, 1):
                    print(f"  {i}. {text}")
        except Exception as e:
            print(f"Error: {str(e)}")
        return
    
    # Process image
    success = process_image(
        args.input,
        args.output,
        method=args.method,
        removal_method=args.removal_method,
        confidence=args.confidence,
        dilation=args.dilation,
        verbose=not args.quiet
    )
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
