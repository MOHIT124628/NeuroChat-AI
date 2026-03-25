import datetime
from llm import generate_answer
from rag import RAG

rag=RAG()

def calculator(expr):
    try:
        return str(eval(expr))
    except:
        return "Invalid expression"
    
def get_time():
    return str(datetime.datetime.now())

def agent(query,chat_history=[]):
    decision_prompt="""
You are AI agent

Decide action:

RAG -> Knowledge questions
CALCULATOR -> math
TIME -> current time
CHAT -> normal conversation

Query:{query}

Respond ONLY:
ACTION: <ACTION_NAME>
"""

    decision=generate_answer(decision_prompt).strip()

    if "CALCULATOR" in decision:
        return calculator(query)
    elif "TIME" in decision:
        return get_time()
    elif "RAG" in decision:
        context=rag.search(query)
        prompt=f"""
You are an AI assistant.

Answer the question using the context below.

IMPORTANT:
- Give ONLY ONE clear and concise answer
- Do NOT give multiple versions
- Do NOT repeat
- Keep it under 3 sentences

Context:
{context}

Question:
{query}

Answer:
"""
        return generate_answer(prompt)
    
    else:
        history_text=""
        for msg in chat_history[-5:]:
            history_text+=f"{msg['role']}: {msg['content']}\n"
        
        prompt=f"""
You are a helpful AI assistant.

Conversation History:
{history_text}

User:{query}
Assistant:
"""
        return generate_answer(prompt)