import asyncio
from decimal import Decimal

import httpx

BASE_URL = "https://api.frankfurter.dev/v2/rate"


async def fetch_rate(client: httpx.AsyncClient, base: str, quote: str) -> Decimal:
    response = await client.get(f"{BASE_URL}/{base}/{quote}")
    response.raise_for_status()
    return Decimal(str(response.json()["rate"]))


async def convert_amount(amount: Decimal) -> dict[str, Decimal]:
    currencies = ["USD", "EUR"]
    async with httpx.AsyncClient(timeout=5.0) as client:
        rates = await asyncio.gather(
            *(fetch_rate(client, "INR", code) for code in currencies)
        )
    return {
        code: (amount * rate).quantize(Decimal("0.01"))
        for code, rate in zip(currencies, rates)
    }
    
    