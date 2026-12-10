# Simple and Modern
import ollama

while True:
    prompt = input("You: ")
    if prompt.lower() in ["exit", "quit"]:
        break
    response = ollama.chat(model="gemma3:1b", messages=[{"role": "user", "content": prompt}])
    print("LLM:", response["message"]["content"])