from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
import httpx
from utils  import CarrierInfo, get_api_key
app = FastAPI(title="Interview API Test", version="1.0")

class Server(BaseModel):
    @app.get("/get-tracking-info") 
    async def get_tracking_info(api_key: str = Depends(get_api_key), carrier: str="", tracking_number: str="", metadata: str=""):
        if not carrier or not tracking_number: 
            raise HTTPException(status_code=400, detail={"Message":"Missing required parameters"})
        carrier = CarrierInfo(carrier=carrier, tracking_number=tracking_number, metadata=metadata)
        return await carrier.send_request()

