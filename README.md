# AG2 LeetCode Problem Generator 🧠🤖

This project demonstrates a **multi-agent collaboration** using the [Autogen](https://github.com/microsoft/autogen) framework (AG2).
It simulates a LeetCode-style coding interview pipeline — where agents collaborate to:

1. **Plan** a coding problem (based on a topic like "binary search" or "string manipulation"),
2. **Generate** a full LeetCode-style problem and solution,
3. **Review** the problem and suggest improvements.

---

## Example Use Case

Run the app to simulate generating and reviewing a coding task:

## Expected flow:

- User gives a topic
- Planner defines the prompt
- Generator creates problem + solution
- Reviewer critiques and terminates.

---

## Project Structure

```bash
ag2_leetcode_generator/
├── main.py               # Entry point
├── agents.py             # Agent definitions (Planner, GeneratorSolver, Reviewer)
├── user.py               # UserProxyAgent setup
├── README.md             # Description
└── requirements.txt      # Python dependencies
```

---

## Setup

### 1. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your OpenAI key

```bash
export OPENAI_API_KEY=your_key_here  # Or use dotenv/local env
```

### 4. Run the main script

```bash
python main.py
```

---

## Author:

Faridun Mirzoev — Fullstack Engineer & AI Explorer
