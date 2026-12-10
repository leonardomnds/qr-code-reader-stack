from fastapi import FastAPI, UploadFile, File, HTTPException
import cv2
import numpy as np

app = FastAPI(title="QR Code Reader")


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/read")
async def read_qr(file: UploadFile = File(...)):
    content = await file.read()

    if not content:
        raise HTTPException(status_code=400, detail="Arquivo vazio")

    image = cv2.imdecode(
        np.frombuffer(content, dtype=np.uint8),
        cv2.IMREAD_COLOR,
    )

    if image is None:
        raise HTTPException(status_code=400, detail="Imagem inválida")

    detector = cv2.QRCodeDetector()
    data, points, _ = detector.detectAndDecode(image)

    if not data:
        return {
            "success": False,
            "data": None,
            "message": "Nenhum QR Code encontrado",
        }

    return {
        "success": True,
        "data": data,
    }
