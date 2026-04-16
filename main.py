from fastapi import FastAPI, Query
import requests
import os
import cv2
import numpy as np
from PIL import Image
from io import BytesIO

app = FastAPI(title="AHMAD RDX AI API")

# 🔑 ImgBB API Key (Yahan apni key dalein ya environment variable use karein)
IMGBB_API_KEY = "YOUR_IMGBB_API_KEY"

def upload_to_imgbb(image_bytes):
    url = "https://api.imgbb.com/1/upload"
    payload = {
        "key": be2413580cb5722d0184157f49b74c0d,
    }
    files = {
        "image": ("output.jpg", image_bytes),
    }
    response = requests.post(url, payload, files=files)
    return response.json()["data"]["url"]

@app.get("/")
def home():
    return {"status": "Online", "owner": "Ahmad Ali Safdar", "brand": "AHMAD RDX AI"}

@app.get("/upscale")
async def upscale(url: str = Query(..., description="Image URL to upscale")):
    try:
        # 1. Image Download
        response = requests.get(url)
        img = Image.open(BytesIO(response.content)).convert("RGB")
        
        # 2. AI Processing (Placeholder logic for Real-ESRGAN)
        # Note: Asli deployment mein model load hone mein time leta hai
        # Hum yahan opencv ka basic super-res use kar sakte hain ya model call
        open_cv_image = np.array(img)
        # Yahan aap apna model logic (model.enhance) add karenge
        
        # 3. Convert back to bytes
        is_success, buffer = cv2.imencode(".jpg", cv2.cvtColor(open_cv_image, cv2.COLOR_RGB2BGR))
        io_buf = BytesIO(buffer)
        
        # 4. Upload to Cloud
        final_link = upload_to_imgbb(io_buf.getvalue())
        
        return {
            "success": True,
            "creator": "AHMAD RDX AI",
            "result": final_link
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
