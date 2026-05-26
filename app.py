"""
Text Remover Application - Streamlit UI
Removes text from images using OCR detection and image inpainting
"""

import streamlit as st
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import cv2
from io import BytesIO
import os

# Set page config
st.set_page_config(
    page_title="Text Remover",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add custom CSS
st.markdown("""
    <style>
        .main-header {
            color: #1f77b4;
            text-align: center;
            margin-bottom: 2rem;
        }
        .instruction-box {
            background-color: #f0f2f6;
            padding: 15px;
            border-radius: 8px;
            margin: 10px 0;
        }
        .result-container {
            border: 2px solid #ddd;
            border-radius: 8px;
            padding: 15px;
            margin: 10px 0;
        }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.markdown("<h1 class='main-header'>🖼️ Text Remover from Images</h1>", unsafe_allow_html=True)
st.markdown("""
    <div class='instruction-box'>
    <strong>Instructions:</strong>
    <ul>
    <li>Upload an image (JPG, PNG, WebP)</li>
    <li>Choose detection method (Paddle OCR or Manual)</li>
    <li>Review and adjust detected text regions</li>
    <li>Download the cleaned image</li>
    </ul>
    </div>
""", unsafe_allow_html=True)

# Import detection module
try:
    from text_detector import detect_text_regions, TextDetectionMethod
except ImportError:
    st.error("❌ Could not import text_detector module. Please ensure text_detector.py is in the same directory.")
    st.stop()

# Sidebar configuration
st.sidebar.title("⚙️ Settings")
detection_method = st.sidebar.radio(
    "Select Detection Method:",
    ["Paddle OCR", "Manual Selection"],
    help="Choose how to identify text regions"
)

inpaint_method = st.sidebar.radio(
    "Select Inpainting Method:",
    ["Telea", "Navier-Stokes"],
    help="Telea is faster, Navier-Stokes gives better results"
)

confidence_threshold = st.sidebar.slider(
    "OCR Confidence Threshold:",
    0.0, 1.0, 0.5,
    help="Only detect text with confidence above this threshold"
)

dilation_factor = st.sidebar.slider(
    "Text Region Dilation:",
    0, 20, 5,
    help="Increase to expand detected text regions"
)

# Main content area
col1, col2 = st.columns(2)

with col1:
    st.subheader("📤 Upload Image")
    uploaded_file = st.file_uploader(
        "Choose an image file",
        type=["jpg", "jpeg", "png", "webp"],
        help="Supported formats: JPG, PNG, WebP"
    )

# Initialize session state
if "original_image" not in st.session_state:
    st.session_state.original_image = None
if "detected_regions" not in st.session_state:
    st.session_state.detected_regions = []
if "extracted_texts" not in st.session_state:
    st.session_state.extracted_texts = []

if uploaded_file is not None:
    # Load and display original image
    st.session_state.original_image = Image.open(uploaded_file).convert("RGB")
    
    with col1:
        st.image(st.session_state.original_image, caption="Original Image", use_column_width=True)
    
    # Detect text regions
    with st.spinner("🔍 Detecting text regions..."):
        try:
            method = TextDetectionMethod.PADDLE if detection_method == "Paddle OCR" else TextDetectionMethod.MANUAL
            
            detected_regions, extracted_texts = detect_text_regions(
                st.session_state.original_image,
                method=method,
                confidence_threshold=confidence_threshold,
                dilation=dilation_factor
            )
            
            st.session_state.detected_regions = detected_regions
            st.session_state.extracted_texts = extracted_texts
            
            if detected_regions:
                st.success(f"✅ Detected {len(detected_regions)} text region(s)")
            else:
                st.info("ℹ️ No text regions detected")
        
        except Exception as e:
            st.error(f"❌ Error during text detection: {str(e)}")
            detected_regions = []
            extracted_texts = []

# Display detected text regions and extracted text
if st.session_state.detected_regions or st.session_state.extracted_texts:
    st.subheader("📝 Detected Text")
    
    # Show extracted text in a text area
    if st.session_state.extracted_texts:
        extracted_text = "\n".join(st.session_state.extracted_texts)
        st.text_area(
            "Extracted Text:",
            value=extracted_text,
            height=150,
            disabled=True,
            help="Text extracted from the image"
        )
    
    # Show number of regions detected
    st.info(f"🎯 Found {len(st.session_state.detected_regions)} text region(s) to remove")

# Process image - remove text
if st.session_state.original_image is not None and st.session_state.detected_regions:
    st.subheader("⚙️ Process Image")
    
    if st.button("🚀 Remove Text from Image", use_column_width=True):
        with st.spinner("🔄 Processing image..."):
            try:
                # Convert PIL image to OpenCV format
                original_cv = cv2.cvtColor(np.array(st.session_state.original_image), cv2.COLOR_RGB2BGR)
                
                # Create mask for text regions
                mask = np.zeros(original_cv.shape[:2], dtype=np.uint8)
                for (x1, y1, x2, y2) in st.session_state.detected_regions:
                    cv2.rectangle(mask, (x1, y1), (x2, y2), 255, -1)
                
                # Apply inpainting
                inpaint_algo = cv2.INPAINT_TELEA if inpaint_method == "Telea" else cv2.INPAINT_NS
                result = cv2.inpaint(original_cv, mask, 3, inpaint_algo)
                
                # Convert back to PIL
                result_pil = Image.fromarray(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
                
                with col2:
                    st.image(result_pil, caption="Cleaned Image (Text Removed)", use_column_width=True)
                
                # Download button
                st.subheader("📥 Download Result")
                img_byte_arr = BytesIO()
                result_pil.save(img_byte_arr, format='PNG')
                img_byte_arr.seek(0)
                
                st.download_button(
                    label="⬇️ Download Cleaned Image (PNG)",
                    data=img_byte_arr,
                    file_name="cleaned_image.png",
                    mime="image/png",
                    use_column_width=True
                )
                
                st.success("✅ Image processing completed successfully!")
            
            except Exception as e:
                st.error(f"❌ Error during image processing: {str(e)}")

elif st.session_state.original_image is not None and not st.session_state.detected_regions:
    with col2:
        st.info("ℹ️ No text regions detected to remove. The image will remain unchanged.")
        st.image(st.session_state.original_image, caption="Original Image (No Changes)", use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; font-size: 12px; margin-top: 2rem;'>
    <p>Text Remover v1.0 | Built with Streamlit | Uses Paddle OCR & OpenCV</p>
    <p>Upload images to remove text automatically or manually select regions</p>
    </div>
""", unsafe_allow_html=True)
