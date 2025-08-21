import requests
from config import MCP_HOST, MCP_PORT, TOP_K
BASE=f'http://{MCP_HOST}:{MCP_PORT}'
def call_retriever(query,k=None):
    payload={'query': query}
    if k: payload['k']=k
    r=requests.post(f"{BASE}/tool/kb_retriever", json=payload, timeout=60); r.raise_for_status(); return r.json()
def call_planner(query, context):
    payload={'query': query,'context': context}
    r=requests.post(f"{BASE}/tool/planner", json=payload, timeout=120); r.raise_for_status(); return r.json()
def call_developer(query, plan, context):
    payload={'query': query,'plan': plan,'context': context}
    r=requests.post(f"{BASE}/tool/developer", json=payload, timeout=300); r.raise_for_status(); return r.json()
def agentic_rag_answer(query):
    ret=call_retriever(query,k=TOP_K)
    hits=ret.get('hits',[])
    context='\n\n'.join([f"Source: {h['source']} | Type: {h['type']} | Score: {h['score']:.3f}\n{h['content']}" for h in hits])
    plan=call_planner(query,context).get('plan','')
    code=call_developer(query,plan,context).get('code','')
    return {'context': context, 'plan': plan, 'code': code}
