from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def answer_question(topic: str, question: str, chunks: list, chunk_ids: list):
    context = "\n\n".join(
        chunk["content"]
        for chunk in chunks
        if chunk["chunk_id"] in chunk_ids
    )

    prompt = f"""
You are a knowledgeable tutor.

Topic: {topic}

Instructions:
1. First check if the answer is clearly present in the DOCUMENT CONTENT.
2. If yes:
   - Answer using ONLY the document.
   - Set source = "document"
3. If no:
   - Give a clear general explanation.
   - Set source = "general"

Return JSON ONLY:
{{
  "answer": "...",
  "source": "document | general"
}}

Document Content:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content

