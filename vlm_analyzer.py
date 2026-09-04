import ollama
import os
from datetime import datetime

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

def save_analysis(image_name, analysis_text):
    """Save the VLM's analysis as a text file next to the screenshots."""
    os.makedirs("analysis_reports", exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_path = f"analysis_reports/{image_name}_report.txt"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(f"Screenshot: {image_name}\n")
        f.write(f"Analyzed: {timestamp}\n")
        f.write("-" * 50 + "\n")
        f.write(analysis_text)
    print(f"Saved report: {report_path}")

if __name__ == "__main__":
    image_name = "02_checkout_step1_mobile"
    result = analyze_screenshot(f"screenshots/{image_name}.png")
    print(result)
    save_analysis(image_name, result)