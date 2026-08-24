from dotenv import load_dotenv
load_dotenv()
import os
from openai import OpenAI
import base64

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def encode_image(image_path):
    """Convert an image file into a text format the API can accept."""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")

def analyze_screenshot(image_path):
    """Send a screenshot to the VLM and ask it to check for UI issues."""
    base64_image = encode_image(image_path)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Look at this webpage screenshot. Are there any visual UI bugs, like overlapping elements, buttons cut off, or misaligned text? Describe what you see."},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
                ]
            }
        ],
        max_tokens=300
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    result = analyze_screenshot("screenshots/02_checkout_step1_mobile.png")
    print(result)
