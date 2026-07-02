import json
from app.semantic_search import semantic_search
from app.llm import client


def build_agent_response(messages):

    latest = messages[-1].content

    conversation = "\n".join(
        f"{m.role}: {m.content}"
        for m in messages
    )

    retrieved = semantic_search(latest, limit=10)

    catalog_text = json.dumps(retrieved, indent=2)

    prompt = f"""
You are an SHL assessment recommendation agent.

Only use the assessments below.

If the request is vague, ask clarifying questions.

If enough information exists, recommend between 1 and 10 assessments.

If asked to compare assessments, compare ONLY using the catalog.

If asked anything outside SHL assessments, politely refuse.

Conversation:

{conversation}

Retrieved assessments:

{catalog_text}

Return ONLY valid JSON:

{{
    "reply":"",
    "recommendations":[
        {{
            "name":"",
            "url":"",
            "test_type":""
        }}
    ],
    "end_of_conversation":false
}}
"""

    response = client.chat.completions.create(
       model="meta-llama/llama-3.3-70b-instruct:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    text = response.choices[0].message.content.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "").replace("```", "").strip()

    return text