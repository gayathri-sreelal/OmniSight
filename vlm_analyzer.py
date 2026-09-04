import ollama
import os
from datetime import datetime
from action_engine import extract_bug_summary, print_summary
from fix_generator import generate_css_fix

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

def save_analysis(image_name, analysis_text, summary, fixes):
    """Save the VLM's analysis, structured summary, and suggested fixes."""
    os.makedirs("analysis_reports", exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_path = f"analysis_reports/{image_name}_report.txt"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(f"Screenshot: {image_name}\n")
        f.write(f"Analyzed: {timestamp}\n")
        f.write("-" * 50 + "\n")
        f.write(f"Bug detected: {summary['bug_detected']}\n")
        f.write(f"Issues found: {summary['issue_count']}\n")
        for i, issue in enumerate(summary['issues'], 1):
            f.write(f"  {i}. {issue}\n")
        if fixes:
            f.write("-" * 50 + "\n")
            f.write("Suggested fixes:\n")
            for i, fix in enumerate(fixes, 1):
                f.write(f"\nFix for issue {i}:\n{fix}\n")
        f.write("-" * 50 + "\n")
        f.write("Full analysis:\n")
        f.write(analysis_text)
    print(f"Saved report: {report_path}")

def analyze_all_screenshots():
    """Run analysis on every screenshot, extract issues, and generate fixes."""
    screenshot_files = [f for f in os.listdir("screenshots") if f.endswith(".png")]
    print(f"Found {len(screenshot_files)} screenshots to analyze.\n")

    for filename in screenshot_files:
        image_name = filename.replace(".png", "")
        image_path = f"screenshots/{filename}"
        print(f"Analyzing {filename}...")
        result = analyze_screenshot(image_path)
        summary = extract_bug_summary(result)
        print_summary(image_name, summary)

        fixes = []
        if summary["bug_detected"]:
            # Only generate a fix for the first issue, to keep runtime reasonable
            top_issue = summary["issues"][0]
            print(f"Generating fix for: {top_issue[:60]}...")
            fix = generate_css_fix(top_issue)
            fixes.append(fix)

        save_analysis(image_name, result, summary, fixes)
        print(f"Done with {filename}.\n")

if __name__ == "__main__":
    analyze_all_screenshots()