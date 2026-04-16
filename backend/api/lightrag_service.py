import os
from pathlib import Path
from django.conf import settings
from lightrag import LightRAG

WORKING_DIR = settings.LIGHTRAG_CONFIG['WORKING_DIR']
WORKING_DIR.mkdir(parents=True, exist_ok=True)

_lightrag_instance = None

def get_lightrag_instance():
    global _lightrag_instance
    if _lightrag_instance is not None:
        return _lightrag_instance
    
    if not settings.LIGHTRAG_CONFIG['API_KEY']:
        raise ValueError("OPENAI_API_KEY is not configured")
    
    os.environ['OPENAI_API_KEY'] = settings.LIGHTRAG_CONFIG['API_KEY']
    if settings.LIGHTRAG_CONFIG['API_BASE']:
        os.environ['OPENAI_BASE_URL'] = settings.LIGHTRAG_CONFIG['API_BASE']
    
    _lightrag_instance = LightRAG(
        working_dir=str(WORKING_DIR),
        llm_model_name=settings.LIGHTRAG_CONFIG['LLM_MODEL'],
    )
    return _lightrag_instance

def insert_document(text: str, rag=None):
    if rag is None:
        rag = get_lightrag_instance()
    rag.insert(text)
    return {"status": "success", "message": "Document inserted successfully"}

def query_document(query: str, mode: str = "hybrid", rag=None):
    if rag is None:
        rag = get_lightrag_instance()
    result = rag.query(query, mode=mode)
    return {"status": "success", "result": result}

def clear_data(rag=None):
    global _lightrag_instance
    if rag is None:
        rag = get_lightrag_instance()
    for file in WORKING_DIR.glob("*"):
        if file.is_file():
            file.unlink()
    _lightrag_instance = None
    return {"status": "success", "message": "Data cleared successfully"}