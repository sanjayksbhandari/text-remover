"""
Test script to verify Text Remover installation and functionality
Run: python test_installation.py
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test if all required modules can be imported"""
    print("=" * 60)
    print("TESTING MODULE IMPORTS")
    print("=" * 60)
    
    modules = {
        'streamlit': 'Streamlit',
        'PIL': 'Pillow',
        'cv2': 'OpenCV',
        'numpy': 'NumPy',
        'paddleocr': 'PaddleOCR',
    }
    
    failed = []
    
    for module, name in modules.items():
        try:
            __import__(module)
            print(f"✅ {name:20} - OK")
        except ImportError as e:
            print(f"❌ {name:20} - FAILED: {str(e)}")
            failed.append(name)
    
    return len(failed) == 0, failed

def test_file_structure():
    """Test if all required files exist"""
    print("\n" + "=" * 60)
    print("TESTING FILE STRUCTURE")
    print("=" * 60)
    
    required_files = {
        'app.py': 'Main Streamlit application',
        'text_detector.py': 'Text detection module',
        'image_utils.py': 'Image utilities',
        'cli_tool.py': 'Command-line tool',
        'config.py': 'Configuration file',
        'requirements.txt': 'Dependencies',
        'README.md': 'Documentation',
        'INSTALLATION.md': 'Installation guide',
    }
    
    project_root = Path(__file__).parent
    missing = []
    
    for filename, description in required_files.items():
        filepath = project_root / filename
        if filepath.exists():
            size = filepath.stat().st_size
            print(f"✅ {filename:20} - OK ({size:,} bytes) - {description}")
        else:
            print(f"❌ {filename:20} - MISSING - {description}")
            missing.append(filename)
    
    return len(missing) == 0, missing

def test_text_detector():
    """Test text detector functionality"""
    print("\n" + "=" * 60)
    print("TESTING TEXT DETECTOR")
    print("=" * 60)
    
    try:
        from text_detector import get_detector, TextDetectionMethod
        print("✅ TextDetector imported successfully")
        
        detector = get_detector()
        print("✅ Detector instance created")
        
        if detector.ocr is not None:
            print("✅ Paddle OCR initialized")
        else:
            print("⚠️  Paddle OCR not initialized (will initialize on first use)")
        
        # Test methods exist
        methods = ['detect_text_paddle', 'remove_text_with_inpaint', 
                   'remove_text_with_blur', 'remove_text_with_color_fill']
        
        for method in methods:
            if hasattr(detector, method):
                print(f"✅ Method '{method}' available")
            else:
                print(f"❌ Method '{method}' not found")
                return False, [method]
        
        return True, []
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False, [str(e)]

def test_image_utils():
    """Test image utilities"""
    print("\n" + "=" * 60)
    print("TESTING IMAGE UTILITIES")
    print("=" * 60)
    
    try:
        from image_utils import ImageProcessor, AdvancedInpainting
        print("✅ ImageProcessor imported successfully")
        print("✅ AdvancedInpainting imported successfully")
        
        # Test static methods
        methods = ['resize_image', 'enhance_contrast', 'convert_to_grayscale',
                   'apply_bilateral_filter', 'visualize_regions']
        
        for method in methods:
            if hasattr(ImageProcessor, method):
                print(f"✅ ImageProcessor.{method}() available")
            else:
                print(f"❌ ImageProcessor.{method}() not found")
                return False, [method]
        
        return True, []
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False, [str(e)]

def test_config():
    """Test configuration module"""
    print("\n" + "=" * 60)
    print("TESTING CONFIGURATION")
    print("=" * 60)
    
    try:
        from config import get_config, PROJECT_ROOT, UPLOAD_DIR, OUTPUT_DIR
        print("✅ Configuration imported successfully")
        
        config = get_config()
        print(f"✅ Configuration loaded: {len(config)} settings")
        
        # Check directories
        print(f"📁 Project root: {PROJECT_ROOT}")
        print(f"📁 Upload directory: {UPLOAD_DIR}")
        print(f"📁 Output directory: {OUTPUT_DIR}")
        
        return True, []
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False, [str(e)]

def test_cli_tool():
    """Test CLI tool"""
    print("\n" + "=" * 60)
    print("TESTING CLI TOOL")
    print("=" * 60)
    
    try:
        from cli_tool import process_image, main
        print("✅ CLI tool imported successfully")
        print("✅ process_image function available")
        print("✅ main function available")
        
        print("\nUsage: python cli_tool.py --input image.jpg --output clean.png")
        print("Use: python cli_tool.py --help for more options")
        
        return True, []
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False, [str(e)]

def create_sample_image():
    """Create a sample image for testing"""
    print("\n" + "=" * 60)
    print("CREATING SAMPLE IMAGE FOR TESTING")
    print("=" * 60)
    
    try:
        from PIL import Image, ImageDraw, ImageFont
        import numpy as np
        
        # Create sample image with text
        img = Image.new('RGB', (400, 300), color='white')
        draw = ImageDraw.Draw(img)
        
        # Draw some text
        text = "Sample Text\nFor Testing"
        draw.text((50, 100), text, fill='black')
        
        # Draw some shapes
        draw.rectangle([30, 200, 370, 280], outline='blue', width=2)
        draw.ellipse([150, 50, 250, 150], outline='red', width=2)
        
        # Save
        sample_path = Path(__file__).parent / "sample_image.jpg"
        img.save(sample_path)
        
        print(f"✅ Sample image created: {sample_path}")
        print(f"   Size: 400x300 pixels")
        print(f"   This image can be used to test the application")
        
        return True, str(sample_path)
    
    except Exception as e:
        print(f"❌ Error creating sample: {str(e)}")
        return False, None

def main():
    """Run all tests"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 15 + "TEXT REMOVER - INSTALLATION TEST" + " " * 10 + "║")
    print("╚" + "=" * 58 + "╝")
    
    results = {
        'Imports': test_imports(),
        'Files': test_file_structure(),
        'TextDetector': test_text_detector(),
        'ImageUtils': test_image_utils(),
        'Config': test_config(),
        'CLITool': test_cli_tool(),
    }
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    all_passed = True
    for test_name, (passed, details) in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status:10} - {test_name}")
        if not passed and details:
            for detail in details:
                print(f"          Details: {detail}")
        all_passed = all_passed and passed
    
    # Create sample image
    print("\n" + "=" * 60)
    sample_ok, sample_path = create_sample_image()
    
    # Final result
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ ALL TESTS PASSED!")
        print("\nYou can now run the application:")
        print("  streamlit run app.py")
        print("\nOr use the CLI tool:")
        print("  python cli_tool.py --input image.jpg --output clean.png")
    else:
        print("❌ SOME TESTS FAILED!")
        print("\nFailing tests:")
        for test_name, (passed, _) in results.items():
            if not passed:
                print(f"  - {test_name}")
        print("\nPlease install missing dependencies:")
        print("  pip install -r requirements.txt")
    
    print("=" * 60 + "\n")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
