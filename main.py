from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from langchain_core.messages import AIMessage, HumanMessage
from pydantic import BaseModel

from src.app.agent import agent


class Request(BaseModel):
    query: str


app = FastAPI(
    title="FASTAPI",
    version="0.0.1",
    description="Version 0"
)


@app.post("/ai/llm/chat")
async def chat(req: Request):
    try:
        res = agent.invoke({"messages": [HumanMessage(content=req.query)]})
        if isinstance(res["messages"][-1], AIMessage) and res["messages"][-1].content is not None:
            return JSONResponse(content={"response": res["messages"][-1].content})
    except Exception as e:
        raise HTTPException(detail=e, status_code=201)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app="main:app", host="0.0.0.0", port=8000, reload=True)
