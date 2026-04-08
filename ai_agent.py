import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

def teach(topic):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are an AI professor."},
            {"role": "user", "content": f"Teach {topic} simply."}
        ]
    )
    return response.choices[0].message.content