from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from langchain_core.messages import AIMessage, HumanMessage
from pydantic import BaseModel

from src.app.agent import agent


class Request(BaseModel):
    query: str


app = FastAPI(title="FASTAPI", version="0.0.1", description="Version 0")
security = HTTPBearer()
SECRET = "Hello"
ALOGORITHM = "HS256"


def verify_token(token: HTTPAuthorizationCredentials = Depends(security)):
    creds = token.credentials
    payload = jwt.decode(creds, SECRET, algorithms=[ALOGORITHM])
    if not payload:
        raise HTTPException(
            detail={"response": "Not authorized"},
            status_code=status.HTTP_401_UNAUTHORIZED,
        )


@app.get("/generate_token")
def generate_token():
    data = {
        "name": "Chanti",
        "password": "12312312",
        "exp": datetime.now(timezone.utc) + timedelta(minutes=15),
    }
    token = jwt.encode(data, SECRET, ALOGORITHM)
    return JSONResponse(content={"token": token})


@app.post("/ai/llm/chat", dependencies=[Depends(verify_token)])
async def chat(req: Request):
    try:
        res = agent.invoke({"messages": [HumanMessage(content=req.query)]})
        if (
            isinstance(res["messages"][-1], AIMessage)
            and res["messages"][-1].content is not None
        ):
            return JSONResponse(content={"response": res["messages"][-1].content})
    except Exception as e:
        raise HTTPException(detail=e, status_code=201)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="main:app", host="0.0.0.0", port=8000, reload=True)
