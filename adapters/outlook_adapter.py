import httpx
import os

class OutlookAdapter:
    def __init__(self):
        self.base_url = os.getenv("OUTLOOK_URL")
        self.token = os.getenv("OUTLOOK_TOKEN")
    
    def send_email(self, to: str, subject: str, body: str) -> dict:
        response = httpx.post(
            f"{self.base_url}/me/sendMail", # replace with actual URL
            headers={"Authorization": f"Bearer {self.token}"},
            json={
                "message": {
                    "subject": subject,
                    "body": {"contentType": "Text", "content": body},
                    "toRecipients": [{"emailAddress": {"address": to}}]
                }
            }
        )
        return {"status": "sent", "to": to} if response.status_code == 202 \
            else {"error": response.text}