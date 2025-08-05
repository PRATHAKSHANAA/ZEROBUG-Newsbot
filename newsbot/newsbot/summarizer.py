import subprocess

def ollama_run(model: str, prompt: str) -> str:
    """
    Run a local Ollama model with the given prompt.
    """
    result = subprocess.run(
        ["ollama", "run", model, prompt],
        capture_output=True, text=True
    )
    return result.stdout.strip()

def summarize_fast(article_text: str) -> str:
    """
    Use a small, fast model for quick factual summarization.
    """
    prompt = f"Summarize the following news article into 3-5 bullet points:\n\n{article_text}"
    return ollama_run("gemma:2b", prompt)

def rewrite_with_style(summary: str, style: str) -> str:
    """
    Rewrite the summary in a chosen style.
    """
    prompt = f"Rewrite the following summary in a {style} style:\n\n{summary}"
    return ollama_run("mistral", prompt)
