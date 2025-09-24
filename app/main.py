from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from utils  import ShippoCall, shipShapCall
from utils  import get_api_key

app = FastAPI(title="Interview API Test", version="1.0")

class Server(BaseModel):
    @app.get("/get-tracking-info") 
    async def get_tracking_info(carrier: str, tracking_number: str, metadata: str="", api_key: str = Depends(get_api_key), ):
        if not carrier or not tracking_number: 
            raise HTTPException(status_code=400, detail={"Message":"Missing required parameters"})
        if carrier == "shipshap":
            return await shipShapCall(tracking_number)
        else:
            return await ShippoCall(carrier, tracking_number, metadata)       


