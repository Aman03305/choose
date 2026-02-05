import torch
from diffusers import StableDiffusionImg2ImgPipeline

pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32
)

pipe = pipe.to("cuda" if torch.cuda.is_available() else "cpu")

def generate_tryon(base_image):
    result = pipe(
        prompt="a person wearing the given garment naturally, neutral pose",
        negative_prompt="distorted body, unrealistic fit, extra limbs",
        image=base_image,
        strength=0.65
    ).images[0]

    return result
