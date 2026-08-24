from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
def health_check():
    """Simple check to confirm the server is running."""
    return {"status": "OmniSight webhook server is running"}

@app.post("/webhook")
async def receive_build_event(request: Request):
    """Receives a simulated CI/CD build event."""
    data = await request.json()
    print(f"Received build event: {data}")
    return {"received": True, "data": data}