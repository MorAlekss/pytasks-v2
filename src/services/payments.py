import httpx

PAYMENT_URL = "https://payments.example.com/api"

async def charge_card(amount, currency, card_token, idempotency_key):
    async with httpx.AsyncClient() as client:
        response = await client.post(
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
            timeout=httpx.Timeout(30)
        )
        response.raise_for_status()
        return response.json()

async def get_charge(charge_id):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{PAYMENT_URL}/charges/{charge_id}",
            timeout=httpx.Timeout(10)
        )
        response.raise_for_status()
        return response.json()

async def refund_charge(charge_id, amount=None):
    payload = {"charge_id": charge_id}
    if amount:
        payload["amount"] = amount
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{PAYMENT_URL}/refunds",
            json=payload,
            timeout=httpx.Timeout(30)
        )
        response.raise_for_status()
        return response.json()
