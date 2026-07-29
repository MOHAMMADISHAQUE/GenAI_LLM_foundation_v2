from src.client import get_client

client = get_client()

system = "You are a concise, helpful assistant"

messages = []

while True:
    user_input = input()
    if user_input == "exit":
        break
    messages.append({"role":"user", "content":user_input})    
    response = client.messages.create(
        messages=messages,
        system=system,
        model="claude-sonnet-4-6",
        max_tokens=1024,
        temperature=0.4 
    )
    print(response.content[0].text)
    messages.append({"role": "assistant", "content": response.content[0].text})
    print(response.stop_reason)
    print(response.usage)


