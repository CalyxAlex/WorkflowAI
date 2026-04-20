from llama_index.llms.ollama import Ollama

def get_llm():
    return Ollama(
        model="gemma4",
        base_url="", # insert URL
        request_timeout=60.0
    )