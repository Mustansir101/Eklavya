# Agent-Based Educational Content Generator

This project demonstrates a lightweight **agent-based AI system** that generates and evaluates educational content for school students. It was built as part of an internship assessment to showcase structured agent design, evaluation logic, and UI-driven workflows.

## Screenshots

![alt text](assets/image-2.png)
![alt text](assets/image-3.png)
![alt text](assets/image.png)

## 🧠 System Overview

The system consists of a simple agent pipeline:

**Generator Agent → Reviewer Agent → Refinement (if needed)**

Each agent has a clear responsibility and communicates using structured JSON inputs and outputs.

## ✨ Features

- Two explicit AI agents with well-defined roles
- Deterministic, structured JSON outputs
- Grade-aware and topic-aware evaluation
- Single-pass refinement loop
- Simple, clear UI built with Streamlit
- Uses Google Gemini via an OpenAI-compatible API

## 🧩 Agents

### 1. Generator Agent

**Responsibility**  
Generates draft educational math content for a given grade and topic.

**Input**

```json
{
  "grade": 4,
  "topic": "Types of angles"
}
```

**Output**

```json
{
  "explanation": "string",
  "mcqs": [
    {
      "question": "string",
      "options": ["A", "B", "C", "D"],
      "answer": "B"
    }
  ]
}
```

Exactly 3 MCQs per generation

### 2. Reviewer Agent

**Responsibility**  
Evaluates the Generator’s output for quality and suitability.

**Inputs**

```
Grade
Topic
Generated content (JSON)
```

**Output**

```json
{
  "status": "pass | fail",
  "feedback": ["string"]
}
```

**Evaluation Criteria**

- Age appropriateness based on grade
- Conceptual correctness
- Topic fidelity (content must address the requested topic)
- MCQs must only test explained concepts

### 3. Refinement Logic

- If the Reviewer returns "fail":
  - The Generator is re-run once
  - Reviewer feedback is embedded into the new prompt
- Only one refinement pass is allowed
- No separate refiner agent is used

## 🖥️ UI (Streamlit)

The Streamlit UI:

- Accepts Grade and Topic as input
- Triggers the full agent pipeline
- Clearly displays :
  - Generator output
  - Reviewer output
  - Refined output (if applicable)

The agent flow is visually obvious without needing to read the code.
