import sys
from agentic_rag_client import agentic_rag_answer
if __name__=='__main__':
    if len(sys.argv)<2:
        print('Usage: python run_gpt.py "your question"'); raise SystemExit(1)
    q=sys.argv[1]
    res=agentic_rag_answer(q)
    print('\n=== PLAN ===\n'); print(res['plan'][:4000])
    print('\n=== CODE ===\n'); print(res['code'][:40000])
