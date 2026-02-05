import base64
from PIL import Image
import io

def decode_and_prepare(base64_str, size=(512, 768)):
    img_bytes = base64.b64decode(base64_str)
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
    img = img.resize(size)
    return img
