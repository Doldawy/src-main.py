from fastapi import FastAPI
from src.lib.auth import jwt_auth
from src.adapters.twilio_adapter import TwilioAdapter
from src.adapters.sendgrid_adapter import SendGridAdapter
from src.adapters.segment_adapter import SegmentAdapter

app = FastAPI(title="Unified Messaging API")

# Initialize adapters
twilio = TwilioAdapter()
sendgrid = SendGridAdapter()
segment = SegmentAdapter()

@app.post("/v1/send")
async def send_message(payload: dict, user=jwt_auth):
    """
    Unified endpoint for sending messages across multiple channels.
    Supported channels: sms, email, track
    """
    channel = payload.get("channel")

    if channel == "sms":
        return twilio.send_sms(payload)

    if channel == "email":
        return sendgrid.send_email(payload)

    if channel == "track":
        return segment.track(payload)

    return {"error": "Unsupported channel"}

@app.post("/v1/track")
async def track_event(payload: dict, user=jwt_auth):
    """
    Unified endpoint for tracking analytics events.
    """
    return segment.track(payload)
