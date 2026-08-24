# OmniSight - Multimodal UI Self-Healing Agent

Automates UI testing by combining Playwright browser automation with a Vision-Language Model to detect visual bugs and generate fixes.

## Modules
- checkout_capture.py — Browser automation, login, checkout flow, responsive screenshots
- webhook_server.py — FastAPI server receiving CI/CD build events
- vlm_analyzer.py — Sends screenshots to GPT-4o for visual bug analysis

## Setup
1. pip install -r requirements.txt
2. playwright install
3. Add OPENAI_API_KEY to a .env file
4. Run: python checkout_capture.py