import httpx
from fastapi import HTTPException,HTTPException, Security, Depends
from fastapi.security import APIKeyHeader
from pydantic import BaseModel


ACCESS_TOKEN ="shippo_test_3b23ad87afa1170f55639bd97c7537895d7d52b7"

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=True)

class CarrierInfo(BaseModel):
    carrier: str 
    tracking_number: str 
    metadata: str=""
    url:str
    method: str="GET"
    
    def __init__(self, carrier, tracking_number, metadata=""):
        super().__init__()
        self.carrier = carrier
        self.tracking_number = tracking_number
        self.metadata = metadata
        if(self.carrier == "shipshap"):
            self.url = "https://api.shipshap.com/v1/trackings/"
        elif(self.carrier == "shippo"):
            self.url = "https://api.goshippo.com/trackings/"
        

    async def send_request(self):
        if self.carrier == "shipshap":
           return await self.shipShapCall()
        elif self.carrier == "shippo":
           return await self.ShippoCall()  
        else:
           return await self.generic_request()
    async def ShippoCall(self):
        if not self.carrier or not self.tracking_number:
            raise HTTPException(status_code=400, detail={"Message":"Missing required parameters"})
        try:
            async with httpx.AsyncClient() as client:
                    response = await client.post(self.url,
                            json={ "carrier": self.carrier, "tracking_number":self.tracking_number, "metadata":self.metadata},
                            headers={"Authorization": f"ShippoToken {ACCESS_TOKEN}"})
                    return response.json()
        except httpx.RequestError as exc:
            raise HTTPException(status_code=500, detail={"message":f"An error occurred while requesting {exc.request.url!r}."})

    async def shipShapCall(self):
        try:
            async with httpx.AsyncClient() as client:
                    response = await client.get(self.url + self.tracking_number)
                    return response.json()
        except httpx.RequestError as exc:
            raise HTTPException(status_code=500, detail={"message":f"An error occurred while requesting {exc.request.url!r}."})
    async def generic_request(self):
        try:
            async with httpx.AsyncClient() as client:
                    response = await client.get(self.url + self.tracking_number)
                    return response.json()
        except httpx.RequestError as exc:
            raise HTTPException(status_code=500, detail={"message":f"An error occurred while requesting {exc.request.url!r}."})

async def get_api_key(api_key: str = Security(api_key_header)):
    valid_api_keys = ["supersecretapikey", "anothersecretkey"] 
    if api_key not in valid_api_keys:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return api_key
