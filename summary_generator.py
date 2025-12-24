from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_executive_summary(topic: str, chunks: list, chunk_ids: list):
    """
    Generates a tutor-style executive summary for a topic
    """

    relevant_text = "\n\n".join(
        chunk["content"]
        for chunk in chunks
        if chunk["chunk_id"] in chunk_ids
    )

    prompt = f"""
You are a professional tutor.

Explain the topic: "{topic}"

Rules:
- Use simple language
- Structured explanation with headings
- No assumptions beyond the content
- Add examples only if present
- Do NOT hallucinate

Content:
{relevant_text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content
