import httpx
from fastapi import HTTPException,HTTPException, Security, Depends
from fastapi.security import APIKeyHeader

ACCESS_TOKEN ="shippo_test_3b23ad87afa1170f55639bd97c7537895d7d52b7"

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=True)


async def ShippoCall(carrier, tracking_number, metadata):
    if not carrier or not tracking_number:
        raise HTTPException(status_code=400, detail={"Message":"Missing required parameters"})
    try:
        async with httpx.AsyncClient() as client:
                response = await client.post("https://api.goshippo.com/tracks/",
                        json={ "carrier": carrier, "tracking_number":tracking_number, "metadata":metadata},
                        headers={"Authorization": f"ShippoToken {ACCESS_TOKEN}"})
                return response.json()
    except httpx.RequestError as exc:
        raise HTTPException(status_code=500, detail={"message":f"An error occurred while requesting {exc.request.url!r}."})

async def shipShapCall(key):
    try:
        async with httpx.AsyncClient() as client:
                response = await client.get("https://api.shipshap.com/v1/tracks/shipshap/" + key)
                return response.json()
    except httpx.RequestError as exc:
        raise HTTPException(status_code=500, detail={"message":f"An error occurred while requesting {exc.request.url!r}."})

async def get_api_key(api_key: str = Security(api_key_header)):
    valid_api_keys = ["supersecretapikey", "anothersecretkey"]
    if api_key not in valid_api_keys:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return api_key
