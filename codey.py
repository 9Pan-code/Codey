import pyttsx3
import os
import subprocess
from groq import Groq

API_KEY = os.environ.get("GROQ_API_KEY")

client = Groq(api_key=API_KEY)

MODEL = "openai/gpt-oss-120b"

OPENED = False


apps = {
}


def speak(text):
    engine = pyttsx3.init("sapi5")
    engine.say(text)
    engine.runAndWait()
    if engine:
        engine.stop()
        del engine

SYSTEM_PROMPT = """
"""
messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

print("==============================")
print("       CODEY MARK VII         ")
print("==============================")
print("Escribe 'salir' para cerrar.\n")
    
while True:

    user_input = input("Tú: ").strip()

    if user_input.lower() == "salir":
        speak("Apagando...")
        break
    
    if "abre" in user_input:
        app = user_input.replace("abre ", "").strip()
        for name, route in apps.items():
            if name in app:
                OPENED = True
                #answer = f"Abriendo {name}"
                subprocess.Popen(route)

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        reasoning_effort="low",
        max_completion_tokens=300
    )
    
    answer = response.choices[0].message.content
    print("\nCodey:", answer, "\n")
    speak(answer)
    OPENED = False

    messages.append({
        "role": "assistant",
        "content": answer
    })

    usage = response.usage
    print(f"[Entrada: {usage.prompt_tokens} | Salida: {usage.completion_tokens} | Total: {usage.total_tokens}]\n ")