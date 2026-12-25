import ollama

model = "gemma3:latest"

messages=[
    {
        "role": "system", 
        "content": "You are a scientific research assistant. Keep your answers clear and concise."
    },
]

while True:
    question = input(">>: ")
    messages.append({"role": "user", "content": question})
    response = ollama.chat(model=model, messages=messages)
    reply = response["message"]["content"]
    print(reply)
    messages.append({"role": "assistant", "content": reply})