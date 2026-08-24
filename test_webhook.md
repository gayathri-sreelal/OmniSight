# Webhook Endpoint Test

Tested the `/webhook` POST endpoint locally using PowerShell's `Invoke-RestMethod`.

**Command used:**

**Result:** Server responded with `200 OK` and correctly echoed back the received data:
```json
{"received": true, "data": {"build_id": 101, "status": "failed", "branch": "staging"}}
```

Confirms the FastAPI webhook server can successfully receive and process simulated CI/CD build events.
