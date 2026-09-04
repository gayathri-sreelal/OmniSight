from fastapi import FastAPI, Request, BackgroundTasks
from checkout_capture import launch_browser, VIEWPORTS, run_flow_for_viewport
from vlm_analyzer import analyze_all_screenshots

app = FastAPI()

@app.get("/")
def health_check():
    """Simple check to confirm the server is running."""
    return {"status": "OmniSight webhook server is running"}

def run_omnisight_pipeline():
    """The full pipeline: capture screenshots, then analyze them for bugs and fixes."""
    print("Starting OmniSight pipeline...")

    playwright, browser = launch_browser()
    for name, size in VIEWPORTS.items():
        run_flow_for_viewport(browser, name, size)
    browser.close()
    playwright.stop()
    print("Screenshots captured. Starting analysis...")

    analyze_all_screenshots()
    print("OmniSight pipeline complete.")

@app.post("/webhook")
async def receive_build_event(request: Request, background_tasks: BackgroundTasks):
    """Receives a simulated CI/CD build event and triggers the OmniSight pipeline."""
    data = await request.json()
    print(f"Received build event: {data}")

    background_tasks.add_task(run_omnisight_pipeline)

    return {"received": True, "message": "OmniSight pipeline triggered", "data": data}