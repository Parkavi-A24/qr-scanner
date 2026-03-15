📸 QR-Pulse: Full-Stack QR Scanner & Decoder
QR-Pulse is a high-performance full-stack application that provides real-time QR code detection and data extraction. Built with a robust FastAPI backend and an intuitive Streamlit frontend, it allows users to scan QR codes seamlessly via live camera feed or file uploads.

🚀 Features
⚡ Dual-Mode Scanning: Supports real-time camera scanning and static image uploads (.jpg, .png).

🌐 API-Driven: Powered by a high-speed FastAPI backend for modular processing.

🖼️ Smart Image Processing: Uses OpenCV for noise reduction and pattern recognition.

🔗 Auto-Link Detection: Instantly identifies URLs and provides direct navigation.

📱 Responsive Design: Modern UI that works smoothly across different screen sizes.

🛠️ Tech Stack
Frontend: Streamlit (Pure Python UI)

Backend: FastAPI (Uvicorn server)

Image Processing: OpenCV & PyZbar

Language: Python 3.10+

📂 Project Structure
Plaintext
qr-scanner-project/
├── backend/
│   ├── main.py          # FastAPI server logic
│   └── utils.py         # Image processing functions
├── frontend/
│   └── app.py           # Streamlit UI
├── requirements.txt      # Project dependencies
└── README.md
🚦 Getting Started
1. Clone the repo
Bash
git clone https://github.com/your-username/qr-pulse.git
cd qr-pulse
2. Install Dependencies
Bash
pip install -r requirements.txt
3. Run the Backend
Bash
uvicorn backend.main:app --reload
4. Run the Frontend (New Terminal)
Bash
streamlit run frontend/app.py
🔧 How It Works
The Streamlit frontend captures an image or video frame.

The image is sent to the FastAPI endpoint via a POST request.

The backend processes the using OpenCV and decodes the QR data with PyZbar.

The decoded information is sent back to the frontend as a JSON response and displayed to the user.
