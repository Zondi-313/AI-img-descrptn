import requests
from config import API_KEY

MODEL_ID = "nlpconnect/vit-gpt2-image-captioning"
URL = f"https://api-inference.huggingface.co/models/{MODEL_ID}"

header = {"Authorization": f"Bearer {API_KEY}"}

def caption_single_image():
    image_source = "Reunion.jpg"

    try:
        with open(image_source, "rb") as f:
            image_byte = f.read()
    except Exception as e:
        print(f"Could not load image from {image_source}\nError: {e}")
        return

    response = requests.post(URL, headers=header, data=image_byte)
    result = response.json()

    if isinstance(result, dict) and "error" in result:
        print(f"Error: {result['error']}")
        return
    
    caption=result[0].get("generated_text", "No caption found")
    print("image", image_source)
    print(f"Caption: {caption}")

if __name__ == "__main__":
    caption_single_image()