from vlm_analyzer import analyze_screenshot
from action_engine import extract_bug_summary
from fix_generator import generate_css_fix
import os
from datetime import datetime

def run_verification_loop(image_path, max_retries=2):
    """
    Simulates the self-healing loop: analyze -> generate fix -> re-analyze to verify.
    In a full production version, the fix would be applied to real code between steps.
    """
    image_name = os.path.basename(image_path).replace(".png", "")
    log = []

    print(f"\n=== Self-Healing Loop: {image_name} ===")

    # Step 1: Initial analysis
    print("Step 1: Initial analysis...")
    analysis = analyze_screenshot(image_path)
    summary = extract_bug_summary(analysis)
    log.append(f"Initial scan: {summary['issue_count']} issue(s) found")

    if not summary["bug_detected"]:
        log.append("No issues detected. No fix needed.")
        save_verification_log(image_name, log)
        return

    attempt = 0
    while attempt < max_retries:
        attempt += 1
        top_issue = summary["issues"][0]
        print(f"Attempt {attempt}: Generating fix for issue...")
        fix = generate_css_fix(top_issue)
        log.append(f"Attempt {attempt} - Issue: {top_issue}")
        log.append(f"Attempt {attempt} - Suggested fix: {fix}")

        # In production: apply `fix` to actual CSS, take a NEW screenshot here.
        # For this simulation, we re-analyze the SAME screenshot to demonstrate the verify step.
        print(f"Attempt {attempt}: Verifying (re-analyzing)...")
        recheck_analysis = analyze_screenshot(image_path)
        recheck_summary = extract_bug_summary(recheck_analysis)

        if recheck_summary["issue_count"] < summary["issue_count"]:
            log.append(f"Attempt {attempt} - Verification: Improvement detected, issue count reduced.")
            break
        else:
            log.append(f"Attempt {attempt} - Verification: Issue still present, retrying." if attempt < max_retries else f"Attempt {attempt} - Verification: Max retries reached.")

    save_verification_log(image_name, log)

def save_verification_log(image_name, log_lines):
    os.makedirs("verification_logs", exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    path = f"verification_logs/{image_name}_verification.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"Self-Healing Verification Log: {image_name}\n")
        f.write(f"Run: {timestamp}\n")
        f.write("-" * 50 + "\n")
        for line in log_lines:
            f.write(line + "\n\n")
    print(f"Saved verification log: {path}")

if __name__ == "__main__":
    run_verification_loop("screenshots/02_checkout_step1_mobile.png")