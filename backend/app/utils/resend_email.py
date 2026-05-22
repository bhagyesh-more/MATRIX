import httpx
from app.core.config import settings

BASE_URL = 'https://api.resend.com'

async def send_email(to: str, subject: str, html: str) -> dict:
    headers = {
        'Authorization': f'Bearer {settings.resend_api_key}',
        'Content-Type': 'application/json'
    }
    payload = {
        'to': to,
        'subject': subject,
        'html': html
    }
    async with httpx.AsyncClient() as client:
        response = await client.post(f'{BASE_URL}/emails', json=payload, headers=headers)
        response.raise_for_status()
        return response.json()
