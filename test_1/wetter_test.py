import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
API_URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
MODELL = "models/gemini-3.5-flash"  
PREISE = {
    "gemini-3.5-flash": (0.10, 0.50),

}


def frage_gemini(prompt: str, modell: str, max_tokens: int = 1000) -> dict:
    antwort = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={
            "model": modell,
            "max_tokens": max_tokens,
            "reasoning_effort": "minimal",
            "messages": [{"role": "user", "content": prompt}],
        },
        timeout=60,
    )
    print(antwort.status_code, antwort.text)
    antwort.raise_for_status()
    return antwort.json()



def kosten_usd(usage: dict, modell: str) -> float:
    preis_in, preis_out = PREISE[modell]
    return usage["prompt_tokens"] / 1_000_000 * preis_in + usage["completion_tokens"] / 1_000_000 * preis_out


if __name__ == "__main__":
    daten = frage_gemini("Was ziehe ich bei 3 Grad und Nieselregen zum Joggen an? Zwei Sätze.", MODELL)
    kosten = kosten_usd(daten["usage"], "gemini-3.5-flash")

    print(daten["choices"][0]["message"]["content"])
    print(daten["choices"][0]["finish_reason"])
    print(daten["usage"])
    print(f"Kosten mit Gemini wären: {kosten:.6f} $")



