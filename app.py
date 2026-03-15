import streamlit as st
import requests

st.set_page_config(page_title="QR Scanner Pro", page_icon="📷")

st.title("📷 Full-Stack QR Scanner")
st.write("Upload an image containing a QR code to decode it.")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display the uploaded image
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)
    
    if st.button("Decode QR Code"):
        with st.spinner("Processing..."):
            # Send file to FastAPI backend
            files = {"file": uploaded_file.getvalue()}
            try:
                response = requests.post("http://localhost:8000/scan", files=files)
                result = response.json()

                if result.get("success"):
                    st.success(f"Decoded Data: {result['data']}")
                else:
                    st.error(result.get("message"))
            except Exception as e:
                st.error(f"Could not connect to backend: {e}")
                