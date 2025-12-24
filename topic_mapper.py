import json
import re
from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def clean_json_response(text: str):
    text = re.sub(r"```json", "", text, flags=re.IGNORECASE)
    text = re.sub(r"```", "", text)
    return text.strip()

def map_topics_to_chunks(topics: dict, chunks: list):
    """
    Returns mapping of topic -> list of chunk_ids
    """
    topic_chunk_map = {}

    for topic in topics.keys():
        chunk_preview = "\n".join(
            f"{chunk['chunk_id']}: {chunk['content'][:180]}"
            for chunk in chunks
        )

        prompt = f"""
You are given a topic and document chunks.

Topic:
{topic}

Chunks:
{chunk_preview}

Task:
Return ONLY a JSON array of chunk_ids that are relevant to this topic.

Example:
[0, 2, 5]
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        raw_output = response.choices[0].message.content
        cleaned = clean_json_response(raw_output)

        try:
            topic_chunk_map[topic] = json.loads(cleaned)
        except json.JSONDecodeError:
            topic_chunk_map[topic] = []

    return topic_chunk_map
