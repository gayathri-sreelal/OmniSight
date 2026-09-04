import ollama

def analyze_screenshot(image_path):
    """Send a screenshot to the local LLaVA model and ask it to check for UI issues."""
    response = ollama.chat(
        model="llava",
        messages=[
            {
                "role": "user",
                "content": "Look at this webpage screenshot. Are there any visual UI bugs, like overlapping elements, buttons cut off, or misaligned text? Describe what you see.",
                "images": [image_path]
            }
        ]
    )
    return response["message"]["content"]

if __name__ == "__main__":
    result = analyze_screenshot("screenshots/02_checkout_step1_mobile.png")
    print(result)