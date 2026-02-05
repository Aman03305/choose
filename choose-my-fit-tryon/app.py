from fastapi import FastAPI
from schemas import TryOnRequest
from pipeline.preprocess import decode_and_prepare
from pipeline.garment_align import align_garment
from pipeline.synthesize import generate_tryon
import base64
import io

app = FastAPI(title="Choose My Fit – TryOn Engine")

@app.post("/tryon")
def tryon(req: TryOnRequest):
    person = decode_and_prepare(req.person_image_base64)
    garment = decode_and_prepare(req.garment_image_base64)

    aligned_garment = align_garment(person, garment)

    # Paste garment roughly (MVP)
    person.paste(aligned_garment, (50, 200), aligned_garment if aligned_garment.mode == "RGBA" else None)

    final_img = generate_tryon(person)

    buffer = io.BytesIO()
    final_img.save(buffer, format="PNG")
    encoded = base64.b64encode(buffer.getvalue()).decode()

    return {
        "image_base64": encoded,
        "note": "Visual guide only. Actual appearance may vary."
    }
