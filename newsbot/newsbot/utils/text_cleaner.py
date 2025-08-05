def clean_text(text: str) -> str:
    """
    Basic text cleaning: removes excessive whitespace and ensures
    safe length for summarization.
    """
    if not text:
        return ""
    text = " ".join(text.split())  # collapse multiple spaces
    return text[:5000]  # keep within Ollama context limit
