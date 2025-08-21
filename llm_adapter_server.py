from typing import List, Dict
import os
class LLMAdapterServer:
    def __init__(self, model: str):
        self.model = model
        self.mode = None
        self.client = None
        # try prodigy utils (from provided reference)
        try:
            import prodigy
            # prodigy may expose configure function or client; try common entrypoints
            try:
                from prodigy.utils import configure_litellm
                configure_litellm()
            except Exception:
                pass
            try:
                # try common client name
                from prodigy_adk import Client as ProdigyClient
                self.client = ProdigyClient()
                self.mode = 'prodigy'
            except Exception:
                # maybe prodigy has a client inside
                if hasattr(prodigy, 'Client'):
                    self.client = getattr(prodigy, 'Client')()
                    self.mode = 'prodigy'
        except Exception:
            pass
        if self.mode is None:
            try:
                import ollama
                self.client = ollama
                self.mode = 'ollama'
            except Exception:
                raise RuntimeError('No LLM backend available. Install prodigy_adk or ollama')
    def chat(self, messages: List[Dict[str,str]]) -> str:
        if self.mode == 'prodigy':
            # Try multiple possible APIs
            if hasattr(self.client, 'chat'):
                return self.client.chat(model=self.model, messages=messages)
            if hasattr(self.client, 'complete'):
                return self.client.complete(messages=messages, model=self.model)
            raise RuntimeError('Prodigy client found but chat API unknown')
        elif self.mode == 'ollama':
            resp = self.client.chat(model=self.model, messages=messages)
            if isinstance(resp, dict):
                return resp.get('message', {}).get('content', '')
            return str(resp)
        else:
            raise RuntimeError('LLMAdapterServer misconfigured')
