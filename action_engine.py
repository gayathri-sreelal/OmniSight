import re

BUG_KEYWORDS = [
    "overlap", "cut off", "cutoff", "misaligned", "misalignment",
    "clipping", "clipped", "broken", "bug", "issue", "problem",
    "not aligned", "unusual", "inconsistent"
]

def extract_bug_summary(analysis_text):
    """Scan VLM analysis text and extract a structured summary."""
    text_lower = analysis_text.lower()

    detected_issues = []
    for keyword in BUG_KEYWORDS:
        if keyword in text_lower:
            # Find the sentence containing this keyword for context
            sentences = re.split(r'(?<=[.!?])\s+', analysis_text)
            for sentence in sentences:
                if keyword in sentence.lower() and sentence.strip() not in detected_issues:
                    detected_issues.append(sentence.strip())

    bug_detected = len(detected_issues) > 0

    return {
        "bug_detected": bug_detected,
        "issue_count": len(detected_issues),
        "issues": detected_issues[:5]  # cap at top 5 to keep it readable
    }

def print_summary(image_name, summary):
    """Print a clean, structured summary to the terminal."""
    print(f"\n--- Summary for {image_name} ---")
    print(f"Bug detected: {summary['bug_detected']}")
    print(f"Issues found: {summary['issue_count']}")
    for i, issue in enumerate(summary['issues'], 1):
        print(f"  {i}. {issue}")

if __name__ == "__main__":
    sample_text = "The Swag Labs title is slightly cut off in the navigation bar. The layout otherwise looks fine."
    summary = extract_bug_summary(sample_text)
    print_summary("test_image", summary)