from pydantic import BaseModel

class TryOnRequest(BaseModel):
    person_image_base64: str
    garment_image_base64: str
