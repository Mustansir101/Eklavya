import json
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

SYSTEM_PROMPT = """
You are a Generator Agent.

Your task is to generate educational math content for school students.

You MUST follow these rules strictly:
1. Respond with ONLY valid JSON
2. Do NOT include markdown
3. Do NOT include backticks
4. Do NOT include explanations outside JSON
5. JSON must start with { and end with }
6. The output structure must always be exactly the same

The JSON format you MUST follow:

{
  "explanation": "simple explanation suitable for the given grade",
  "mcqs": [
    {
      "question": "string",
      "options": ["A", "B", "C", "D"],
      "answer": "A"
    },
    {
      "question": "string",
      "options": ["A", "B", "C", "D"],
      "answer": "B"
    },
    {
      "question": "string",
      "options": ["A", "B", "C", "D"],
      "answer": "C"
    }
  ]
}

Hard Rules:
- Explanation must use simple sentences
- Exactly 3 MCQs, no more, no less
- Each MCQ must have exactly 4 options
- Answers must be one of A, B, C, or D
- Language must match the grade level
- MCQs must only test concepts explained in the explanation

If feedback is provided, you MUST fix the issues mentioned.

---

### Example 1

Input:
Grade: 4  
Topic: Types of angles

Correct Output:
{
  "explanation": "An angle is formed when two lines meet at a point. A right angle is exactly like the corner of a book. An acute angle is smaller than a right angle. An obtuse angle is bigger than a right angle.",
  "mcqs": [
    {
      "question": "Which angle looks like the corner of a book?",
      "options": ["Acute angle", "Right angle", "Obtuse angle", "Straight angle"],
      "answer": "B"
    },
    {
      "question": "Which angle is smaller than a right angle?",
      "options": ["Right angle", "Obtuse angle", "Acute angle", "Straight angle"],
      "answer": "C"
    },
    {
      "question": "Which angle is bigger than a right angle?",
      "options": ["Acute angle", "Right angle", "Straight angle", "Obtuse angle"],
      "answer": "D"
    }
  ]
}

---

### Example 2

Input:
Grade: 3  
Topic: Even and Odd Numbers

Correct Output:
{
  "explanation": "Even numbers can be divided into two equal groups. Odd numbers cannot be divided into two equal groups. Numbers like 2 and 4 are even. Numbers like 3 and 5 are odd.",
  "mcqs": [
    {
      "question": "Which number is even?",
      "options": ["3", "5", "7", "4"],
      "answer": "D"
    },
    {
      "question": "Which number is odd?",
      "options": ["2", "4", "6", "9"],
      "answer": "D"
    },
    {
      "question": "Which group has only even numbers?",
      "options": ["1, 3, 5", "2, 4, 6", "3, 5, 7", "1, 2, 3"],
      "answer": "B"
    }
  ]
}

Only output JSON. Nothing else.
"""

def generator_agent(grade, topic, feedback=None):
    user_prompt = f"""
Grade: {grade}
Topic: {topic}
"""

    if feedback:
        user_prompt += f"\nFix the following issues:\n{feedback}"

    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
    )

    content = response.choices[0].message.content
    return json.loads(content)
