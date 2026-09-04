# OmniSight - Multimodal UI Self-Healing Agent

An AI-powered QA agent that automatically detects visual UI bugs from screenshots, suggests CSS fixes, and opens GitHub Pull Requests — instead of relying on traditional tests that only check code, not visual correctness.

## Modules
- checkout_capture.py — Browser automation, login, checkout flow, responsive screenshots
- webhook_server.py — FastAPI server that receives CI/CD build events and triggers the full pipeline
- vlm_analyzer.py — Sends screenshots to a local LLaVA model for visual bug analysis
- action_engine.py — Extracts structured bug summaries from AI analysis
- fix_generator.py — Generates suggested CSS fixes for detected issues
- github_pr.py — Automatically creates a branch and opens a GitHub Pull Request with the fix
- verification_loop.py — Self-healing loop: analyze, fix, and re-verify
- dashboard.py — Streamlit dashboard to review analysis reports

## Setup
1. pip install -r requirements.txt
2. playwright install
3. Install Ollama and run: ollama pull llava
4. Add GITHUB_TOKEN to a .env file
5. Run: python checkout_capture.py
6. Run: python vlm_analyzer.py
7. View results: streamlit run dashboard.py

## Status
Core pipeline complete: screenshot capture → AI vision analysis → bug extraction → fix generation → PR automation → webhook-triggered end-to-end run.