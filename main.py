# main.py
import streamlit as st
from utils.image_processor import validate_image, load_image, extract_text

st.set_page_config(page_title="Product Image Identifier", layout="centered")
st.title("🛒 Product Image Processing & Identification")

uploaded_file = st.file_uploader(
    "Upload a product image (JPG/PNG, max 5MB)", 
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    # Step 1: Validate image
    is_valid, message = validate_image(uploaded_file)
    if not is_valid:
        st.error(message)
    else:
        st.success(message)

        # Step 2: Load and display image
        try:
            image = load_image(uploaded_file)
            st.image(image, caption="Uploaded Product Image", use_column_width=True)

            # Step 3: OCR text extraction
            with st.spinner("🔍 Extracting product name..."):
                extracted_text = extract_text(image)

            st.subheader("📄 Extracted Product Text:")
            st.write(extracted_text)

        except Exception as e:
            st.error(f"⚠️ {e}")
else:
    st.info("Please upload an image to proceed.")