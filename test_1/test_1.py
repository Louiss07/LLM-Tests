import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def frage_modell(prompt: str, modell: str) -> str:
    antwort = requests.post(
        OLLAMA_URL,
        json={"model": modell, "prompt": prompt, "stream": False},
        timeout=120,
    )
    antwort.raise_for_status()
    return antwort.json()["response"]

print(frage_modell("Was koche ich mit Kartoffeln, Lauch und Sahne? Ein Satz.", "gemma3:4b"))