from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
from io import BytesIO
import hashlib

app = FastAPI(title="ForensiLens API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "project": "ForensiLens",
        "status": "Backend running"
    }

@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    allowed = ["image/jpeg", "image/png"]

    if file.content_type not in allowed:
        raise HTTPException(
            status_code=400,
            detail="Only JPEG and PNG supported"
        )

    data = await file.read()

    if len(data) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Image must be under 10 MB"
        )

    try:
        image = Image.open(BytesIO(data))
        image.verify()
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid image file"
        )

    return {
        "project": "ForensiLens",
        "status": "Analysis received",
        "file_name": file.filename,
        "sha256": hashlib.sha256(data).hexdigest(),
        "verdict": "Inconclusive",
        "ai_detector": "Not connected",
        "forgery_detector": "Not connected",
        "face_detector": "Not connected",
        "message": "Detection models are pending integration"
    }
