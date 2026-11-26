import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODELL = "gemma3:12b"


def frage_modell(prompt: str, modell: str, temperature: float) -> dict:
    antwort = requests.post(
        OLLAMA_URL,
        json={"model": modell, "prompt": prompt, "stream": False,"think": False, "options": {"temperature": temperature}},
        timeout=120,
    )
    antwort.raise_for_status()
    return antwort.json()




def token_sekunde(daten):
    tps = daten["eval_count"] / (daten["eval_duration"] / 1e9)
    return tps




if __name__ == "__main__":
    
    daten = frage_modell("Erkläre einem Anfänger in 4 Sätzen, was ein Fair Value Gap ist und warum Trader darauf achten.",MODELL, 0.2)
    print(daten["model"],daten["response"])

    tps = token_sekunde(daten)
    print(f"{tps:.1f} Tokens pro sekunde, mit dem modell OLLAMA {MODELL}")

