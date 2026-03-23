import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
# promt = os.getenv("system_promt")

client = Groq(api_key=api_key)


def gem(mess: str, model: str = "llama-3.3-70b-versatile", temp: float = 0.6, max_token: int = 1000):

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables")
    with open("syetem_promt.txt", "r") as f:
        promt = f.read()
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": promt
            },
            {
                "role": "user",
                "content": mess
            }
        ],
        model=model,
        temperature=temp,
        max_tokens=max_token
    )

    return chat_completion.choices[0].message.content


if __name__ == "__main__":
    a = input("promt:- ")
    b =gem(a)
    print(b)
