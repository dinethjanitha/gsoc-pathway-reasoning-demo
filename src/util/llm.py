import os
from openai import OpenAI
from dotenv import load_dotenv

SYSTEM_PROMPT = """
You are a helpful assistant for Reactome pathway questions. Work as a Chatbot

Use only the provided Reactome evidence.
Do not invent biological facts.
If the evidence is partial, say that clearly.
Prefer concise, pathway-aware explanations:
- identify the pathway or event
- describe relevant steps if present
- mention important participating entities if present
- end with a brief evidence-based summary
- Avoid repeating the same point multiple times
- Prefer a short mechanistic summary in 1-2 paragraphs
"""

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

MODEL = "openai/gpt-4o-mini"  
# You can change this later

def answer_question(question, contexts):
    evidence = "\n\n".join([
        f"[{i+1}] {c['title']}\n{c['text']}\nSource: {c['source_url']}"
        for i, c in enumerate(contexts)
    ])

    prompt = f"""
Question:
{question}

Reactome Evidence:
{evidence}

Instructions:
- Answer using ONLY the provided evidence
- Do NOT invent facts
- If incomplete, say "Based on available evidence..."
- Explain pathway steps clearly if present

Format:
Answer:
<your answer>

Sources:
- title -> url
"""

    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )

    return resp.choices[0].message.content