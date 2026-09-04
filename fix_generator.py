import ollama

def generate_css_fix(issue_description):
    """Ask the AI to suggest a CSS fix for a described UI issue."""
    prompt = f"""You are a frontend developer. A UI testing tool found this issue on a webpage:

"{issue_description}"

Suggest a specific CSS fix (using Tailwind CSS classes or plain CSS) that would likely resolve this issue. Keep your answer short — just the code and a one-line explanation."""

    response = ollama.chat(
        model="llava",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]

if __name__ == "__main__":
    sample_issue = "The 'Add to Cart' buttons are cut off, making it difficult to see the entire button."
    fix = generate_css_fix(sample_issue)
    print("Suggested fix:\n")
    print(fix)