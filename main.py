import ollama

model = "gemma3:latest"

response = ollama.chat(model=model, messages=[{"role": "user", "content": "Write a poem about 2026"}])

print(response)