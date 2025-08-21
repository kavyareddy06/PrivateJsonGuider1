from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from retriever import Retriever
from llm_adapter_server import LLMAdapterServer
from config import MCP_HOST, MCP_PORT, LLM_MODEL, SYSTEM_INSTRUCTIONS, TOP_K
import uvicorn
app = FastAPI(title='MCP-Style Tool Server')
retriever=None
llm=None
class RetrieverRequest(BaseModel):
    query: str
    k: Optional[int]=None
class PlannerRequest(BaseModel):
    query: str
    context: str
class DeveloperRequest(BaseModel):
    query: str
    plan: str
    context: str
def get_retriever():
    global retriever
    if retriever is None:
        retriever=Retriever()
    return retriever
def get_llm():
    global llm
    if llm is None:
        llm=LLMAdapterServer(model=LLM_MODEL)
    return llm
@app.post('/tool/kb_retriever')
def kb_retriever(req: RetrieverRequest):
    try:
        r=get_retriever()
        k=req.k or TOP_K
        hits=r.search(req.query,k=k)
        return {'ok': True, 'hits': hits}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
@app.post('/tool/planner')
def planner(req: PlannerRequest):
    try:
        llm_client=get_llm()
        messages=[{'role':'system','content': SYSTEM_INSTRUCTIONS['planner']},
                  {'role':'user','content': f"Query:\n{req.query}\n\nContext:\n{req.context}"}]
        text=llm_client.chat(messages)
        return {'ok': True, 'plan': text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
@app.post('/tool/developer')
def developer(req: DeveloperRequest):
    try:
        llm_client=get_llm()
        messages=[{'role':'system','content': SYSTEM_INSTRUCTIONS['developer']},
                  {'role':'user','content': f"Query:\n{req.query}\n\nPlan:\n{req.plan}\n\nContext:\n{req.context}"}]
        code=llm_client.chat(messages)
        return {'ok': True, 'code': code}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
if __name__=='__main__':
    uvicorn.run('mcp_server:app', host=MCP_HOST, port=MCP_PORT, log_level='info')
