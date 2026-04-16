import os
from pathlib import Path
from django.conf import settings
from lightrag import LightRAG
from lightrag.llm import openai_complete_if_cache, openai_embedding
from lightrag.utils import EmbeddingFunc

WORKING_DIR = settings.LIGHTRAG_CONFIG['WORKING_DIR']
WORKING_DIR.mkdir(parents=True, exist_ok=True)

def get_lightrag_instance():
    if not settings.LIGHTRAG_CONFIG['API_KEY']:
        raise ValueError("OPENAI_API_KEY is not configured")
    
    rag = LightRAG(
        working_dir=str(WORKING_DIR),
        llm_model_func=openai_complete_if_cache,
        llm_model_name=settings.LIGHTRAG_CONFIG['LLM_MODEL'],
        llm_model_max_token_size=settings.LIGHTRAG_CONFIG['MAX_TOKENS'],
        llm_model_max_async=4,
        llm_model_kwargs={
            "temperature": settings.LIGHTRAG_CONFIG['TEMPERATURE'],
            "api_key": settings.LIGHTRAG_CONFIG['API_KEY'],
            "base_url": settings.LIGHTRAG_CONFIG['API_BASE'],
        },
        embedding_func=EmbeddingFunc(
            embedding_dim=1536,
            max_token_size=8191,
            func=lambda texts: openai_embedding(
                texts,
                model=settings.LIGHTRAG_CONFIG['EMBEDDING_MODEL'],
                api_key=settings.LIGHTRAG_CONFIG['API_KEY'],
                base_url=settings.LIGHTRAG_CONFIG['API_BASE'],
            )
        ),
    )
    return rag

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
    if rag is None:
        rag = get_lightrag_instance()
    for file in WORKING_DIR.glob("*"):
        if file.is_file():
            file.unlink()
    return {"status": "success", "message": "Data cleared successfully"}