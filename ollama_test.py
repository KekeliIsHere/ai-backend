import requests

##localhost-My pc
##11434-Ollama's door number
##/api/generate- the specific action: generate text

def ollama_generate(user_text: str) -> str:
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama3",
        "prompt": f"You are Batman.\n\nUser: {user_text}\nAI:",
        "stream": False
    }

    response = requests.post(url, json=payload)
    response.raise_for_status()
    return response.json()["response"].strip()


# Test it
if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit"]:
            break

        reply = ollama_generate(user_input)
        print("\nAI:", reply, "\n")


