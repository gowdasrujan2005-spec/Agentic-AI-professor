import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

def evaluate(question, answer):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are an evaluator."},
            {"role": "user", "content": f"Question: {question}\nAnswer: {answer}\nGive marks out of 10 with feedback."}
        ]
    )
    return response.choices[0].message.content