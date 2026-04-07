import requests

WEBHOOK_URL = "https://hooks.example.com"
SLACK_URL = "https://slack.example.com/api"

def send_webhook(event, payload):
    response = requests.post(
        f"{WEBHOOK_URL}/events/{event}",
        json=payload,
        timeout=5
    )
    response.raise_for_status()
    return response.json()

def send_slack_message(channel, message, token):
    response = requests.post(
        f"{SLACK_URL}/chat.postMessage",
        json={"channel": channel, "text": message},
        headers={"Authorization": f"Bearer {token}"}
    )
    response.raise_for_status()
    return response.json()

def get_slack_channel_info(channel_id, token):
    response = requests.get(
        f"{SLACK_URL}/conversations.info",
        params={"channel": channel_id},
        headers={"Authorization": f"Bearer {token}"}
    )
    response.raise_for_status()
    return response.json()
