from pathlib import Path
import os
KB_DIR = os.environ.get("KB_DIR", "knowledge_base")
INDEX_DIR = os.environ.get("INDEX_DIR", "index_store")
Path(KB_DIR).mkdir(parents=True, exist_ok=True)
Path(INDEX_DIR).mkdir(parents=True, exist_ok=True)
MCP_HOST = os.environ.get("MCP_HOST", "127.0.0.1")
MCP_PORT = int(os.environ.get("MCP_PORT", "9000"))
LLM_MODEL = os.environ.get("LLM_MODEL", "prodigy-llm/fake-model")
MAX_CONTEXT_CHARS = int(os.environ.get("MAX_CONTEXT_CHARS", "12000"))
TOP_K = int(os.environ.get("TOP_K", "6"))
PDF_CHUNK_SIZE = int(os.environ.get("PDF_CHUNK_SIZE", "1500"))
PDF_CHUNK_OVERLAP = int(os.environ.get("PDF_CHUNK_OVERLAP", "150"))
JSON_RAW_CHUNK_SIZE = int(os.environ.get("JSON_RAW_CHUNK_SIZE", "3000"))
SYSTEM_INSTRUCTIONS = {
    "planner": "You are a senior systems/UI architect. Given a user query and retrieved context, produce a precise numbered plan.",
    "developer": "You are a meticulous senior engineer. Generate end-to-end production-grade code based on the plan and retrieved JSON."
}
