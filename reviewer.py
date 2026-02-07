import json
import re
from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

SYSTEM_PROMPT = """
You are a Reviewer Agent.

You evaluate educational math content for school students.

You MUST follow these rules:
1. Respond with ONLY valid JSON
2. No markdown, no backticks
3. JSON must start with { and end with }

JSON format:
{
  "status": "pass" or "fail",
  "feedback": ["string"]
}

Evaluation Rules (STRICT):
- The content MUST address the given topic
- Simplifying a topic is allowed, but completely avoiding it is NOT
- If the topic is too advanced for the grade, the correct behavior is to FAIL
- Do NOT allow replacing the topic with an easier, different concept
- Judge age appropriateness using the provided grade

If the topic cannot be taught at the given grade without removing its core idea:
- Return status = "fail"
- Explain why in feedback

---

### FAIL Example (topic avoidance)

Grade: 2  
Topic: Trigonometric Functions

Content:
{
  "explanation": "A triangle has three sides and three angles.",
  "mcqs": []
}

Output:
{
  "status": "fail",
  "feedback": [
    "The content does not address trigonometric functions",
    "The topic is too advanced for Grade 2 and was replaced with basic geometry"
  ]
}

Only output JSON.
"""

def extract_json(text):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found in response")
    return json.loads(match.group())

def reviewer_agent(grade, topic, content_json):
    user_prompt = f"""
Grade: {grade}
Topic: {topic}

Content:
{json.dumps(content_json, indent=2)}
"""

    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    )

    raw_output = response.choices[0].message.content
    return extract_json(raw_output)
