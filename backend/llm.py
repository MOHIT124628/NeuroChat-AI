import google.generativeai as genai
import os

genai.configure(api_key="AIzaSyDuzytQY4YKy1aOrPBF-UDKHMwA6qPTWCI")

model=genai.GenerativeModel("gemini-2.5-flash")

def generate_answer(prompt):
    response=model.generate_content(prompt)
    text = response.text.strip()

    return text.split("\n")[0]
