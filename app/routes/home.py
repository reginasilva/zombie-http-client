from fastapi import APIRouter, HTTPException
from app.http_client import HttpClient

router = APIRouter()
client = HttpClient()

@router.get("/")
def get_home():
    response = client.get("https://httpbin.org/json")  #  mocked external API call
    
    if response is None:
        raise HTTPException(status_code=504, detail="External service not available")
    
    return response