import re

from fastapi import FastAPI, Request

app = FastAPI(title="KoreOrchestrate Dialog Service")

CLAIMS = {
    "AB12345678": {"status": "Approved - payment released", "amount_inr": 45000, "settled_on": "2026-08-12"},
    "CD87654321": {"status": "Under verification by surveyor", "amount_inr": 12000, "eta_days": 4},
}


@app.post("/kore-webhook")
async def kore_webhook(request: Request):
    payload = await request.json()
    intent = payload.get("intent", "")
    slots = payload.get("slots", {})

    if intent == "check_claim_status":
        policy = str(slots.get("policy_number", "")).upper()
        if not re.fullmatch(r"[A-Z]{2}\d{8}", policy):
            return {"status": "slot_fill", "entity": "policy_number",
                    "message": "Please share your policy number (e.g. AB12345678)."}
        claim = CLAIMS.get(policy)
        if not claim:
            return {"status": "done", "message": f"No claim found under {policy}. Please verify with your agent."}
        msg = f"Claim on policy {policy}: {claim['status']}. Amount: Rs. {claim['amount_inr']}."
        if "eta_days" in claim:
            msg += f" Expected update in {claim['eta_days']} days."
        return {"status": "done", "message": msg}

    return {"status": "done", "message": "You can ask for 'claim status' or 'policy document'."}


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8075)
