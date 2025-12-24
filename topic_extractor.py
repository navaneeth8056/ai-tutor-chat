import json
import re
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def clean_json_response(text: str):
    """
    Removes markdown code blocks like ```json ... ```
    and returns clean JSON string
    """
    text = re.sub(r"```json", "", text, flags=re.IGNORECASE)
    text = re.sub(r"```", "", text)
    return text.strip()

def extract_topics_from_chunks(chunks, max_chunks=12):
    """
    Extracts topics and subtopics from document chunks
    """

    sample_text = "\n\n".join(
        f"- {chunk['content'][:300]}"
        for chunk in chunks[:max_chunks]
    )

    prompt = f"""
You are an expert teacher.

From the following learning content:
1. Identify the MAIN TOPICS
2. For each topic, list 3–5 SUBTOPICS
3. Keep titles short and clear
4. Output STRICT JSON only (no markdown, no explanation)

Format:
{{
  "Topic Name": ["Subtopic 1", "Subtopic 2"]
}}

Content:
{sample_text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    raw_output = response.choices[0].message.content

    cleaned_output = clean_json_response(raw_output)

    try:
        return json.loads(cleaned_output)
    except json.JSONDecodeError:
        return {
            "error": "Failed to parse topics",
            "raw": raw_output
        }
