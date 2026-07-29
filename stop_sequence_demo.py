from src.client import get_client

client = get_client()

prompt ="""Q: What's 2+2?
A: 4
Q: What's 3+3?
A:""" 

messages = [{"role": "user", "content": prompt}]

response1 = client.messages.create(
        messages=messages,
        model="claude-sonnet-4-6",
        max_tokens=1024,
        temperature=0.4 
    )
print(response1.content[0].text)
print(response1.stop_reason)

response2 = client.messages.create(
        messages=messages,
        model="claude-sonnet-4-6",
        max_tokens=1024,
        temperature=0.4,
        stop_sequences=["Q:"]
    )
print(response2.content[0].text)
print(response2.stop_reason)