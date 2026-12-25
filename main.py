import ollama

model = "gemma3:latest"

messages=[
    {
        "role": "system", 
        "content": "You are a scientific research assistant. Keep your answers clear and concise."
    },
    {
        "role": "user", 
        "content": "Is mitochondria the powerhouse of the cell?"
    }]

response = ollama.chat(model=model, messages=messages)

print(response["message"]["content"])