import httpx

from .schemas import ProductOut


async def fetch(client: httpx.AsyncClient, code: int, timeout: float) -> ProductOut:
    response = await client.get(f"/products/{code}", timeout=timeout)
    response.raise_for_status()
    return ProductOut.model_validate(response.json())
