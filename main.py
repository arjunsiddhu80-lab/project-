
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agents.graph import graph
import uvicorn
import traceback
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5174", "http://127.0.0.1:5174", "http://localhost:5177"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from typing import Optional

class ChatRequest(BaseModel):
    message: Optional[str] = None

@app.post("/chat")
def chat(req: ChatRequest):
    try:
        logger.info(f"Received message: '{req.message}'")
        if not req.message or not req.message.strip():
            return {"response": "Please enter a message."}
        
        logger.info(f"Invoking graph with message: {req.message}")
        result = graph.invoke({"input": req.message})
        logger.info(f"Graph result: {result}")
        return {"response": result["output"]}
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        logger.error(traceback.format_exc())
        return {"response": f"Error: {str(e)}"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)
