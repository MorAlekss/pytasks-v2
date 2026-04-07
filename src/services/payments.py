import requests

PAYMENT_URL = "https://payments.example.com/api"

def charge_card(amount, currency, card_token, idempotency_key):
    response = requests.post(
        f"{PAYMENT_URL}/charges",
        json={
            "amount": amount,
            "currency": currency,
            "source": card_token
        },
        headers={
            "Idempotency-Key": idempotency_key,
            "Content-Type": "application/json"
        },
        timeout=30
    )
    response.raise_for_status()
    return response.json()

def get_charge(charge_id):
    response = requests.get(
        f"{PAYMENT_URL}/charges/{charge_id}",
        timeout=10
    )
    response.raise_for_status()
    return response.json()

def refund_charge(charge_id, amount=None):
    payload = {"charge_id": charge_id}
    if amount:
        payload["amount"] = amount
    response = requests.post(
        f"{PAYMENT_URL}/refunds",
        json=payload,
        timeout=30
    )
    response.raise_for_status()
    return response.json()
