from fastapi import FastAPI, UploadFile, File
import uvicorn
import cv2
import numpy as np

app = FastAPI()

@app.post("/scan")
async def scan_qr(file: UploadFile = File(...)):
    # Read image from upload
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # Initialize QR Code detector
    detector = cv2.QRCodeDetector()
    data, bbox, _ = detector.detectAndDecode(img)

    if data:
        return {"success": True, "data": data}
    return {"success": False, "message": "No QR code detected"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
    