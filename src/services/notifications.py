import httpx

WEBHOOK_URL = "https://hooks.example.com"
SLACK_URL = "https://slack.example.com/api"

async def send_webhook(event, payload):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{WEBHOOK_URL}/events/{event}",
            json=payload,
            timeout=httpx.Timeout(5)
        )
        response.raise_for_status()
        return response.json()

async def send_slack_message(channel, message, token):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{SLACK_URL}/chat.postMessage",
            json={"channel": channel, "text": message},
            headers={"Authorization": f"Bearer {token}"}
        )
        response.raise_for_status()
        return response.json()

async def get_slack_channel_info(channel_id, token):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{SLACK_URL}/conversations.info",
            params={"channel": channel_id},
            headers={"Authorization": f"Bearer {token}"}
        )
        response.raise_for_status()
        return response.json()
