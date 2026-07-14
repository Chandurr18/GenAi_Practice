# 🧭 BIG PICTURE (What You’ll Build)

By the end, you’ll have:

* A system that reads GitHub repos
* Answers questions about code
* Suggests fixes
* Acts like an AI agent

---

# 🧱 PHASE 0 — Absolute Basics (Weeks 1–2)

👉 If you skip this, everything later will feel impossible.

## 🎯 Goal:

Understand **how code + GitHub works**

---

## 🧠 What to Learn

### 1. Python (core language)

You need:

* Variables
* Loops
* Functions
* Lists / Dictionaries
* File handling

👉 Why?
Your entire system will be written in Python.

---

### 2. Git & GitHub

Learn:

* What is a repository
* Clone a repo
* Commit & push
* File structure

👉 Why?
Your AI will *read GitHub repos*.

---

### 3. Basic Terminal Usage

* `cd`, `ls`, `mkdir`
* Running Python files

---

## 🛠 What You Should DO (Very Important)

### Mini Project:

* Clone a GitHub repo
* Write a Python script that:

  * Opens `.py` files
  * Prints their content

👉 That’s your **first step toward repo understanding**

---

## ⏱ Daily Plan (Simple)

* Day 1–3 → Python basics
* Day 4–5 → GitHub basics
* Day 6–7 → Mini project

---

# 🤖 PHASE 1 — Understanding AI Models (Week 3)

## 🎯 Goal:

Understand how to *talk to an AI model*

---

## 🧠 What to Learn

### 1. What is an LLM?

---

### 2. Prompting

---

### 3. Tokens & Context
---

### 4. explain what is Ollama and how to integrate

### 5. 🛠 Practice Tasks

* Give it a Python file → ask explanation
* Ask it to fix a bug
* Ask it to summarize code


---

# 📦 PHASE 2 — Reading GitHub Repos Programmatically (Week 4)

## 🎯 Goal:

Make your system *read and understand repo structure*

---

## 🧠 What to Learn

### 1. GitHub API (basic use)

* Fetch repo files
* Get directory structure

---

### 2. File Parsing

You’ll:

* Walk through folders
* Read `.py`, `.js`, etc.

---

## 🛠 Build This

### Project:

Write a script that:

1. Clones a repo
2. Loops through files
3. Extracts:

   * File name
   * Code content

---

### Example Output:

```
File: auth.py
Contains: login(), logout()
```

---

## 🧠 Why This Matters:

This becomes your **AI’s “eyes”**

---

# 🔍 PHASE 3 — RAG System (CORE PART) (Weeks 5–6)

👉 This is the MOST IMPORTANT phase.

---

## 🎯 Goal:

Let AI **search code intelligently**

---

## 🧠 Problem:

LLM cannot read full repo → too big

---

## 💡 Solution:

RAG = Retrieval Augmented Generation

---

## 🧠 What to Learn

### 1. Embeddings

Convert code → numbers

---

### 2. Vector Database

Store and search embeddings

---

## 🛠 Tools (FREE)

* FAISS
* LangChain

---

## 🛠 Build This

### Step-by-step:

1. Split code into chunks
2. Convert each chunk → embedding
3. Store in FAISS
4. Ask question → retrieve relevant chunks
5. Send to LLM

---

## 🧪 Example

User asks:

> “Where is login logic?”

System:

* Searches embeddings
* Finds relevant files
* Sends them to LLM

---

## 🧠 Result:

Now your AI actually **understands large repos**

---

# 🤖 PHASE 4 — Add Agent Behavior (Weeks 7–8)

## 🎯 Goal:

Make AI **take actions, not just answer**

---

## 🧠 What to Learn

### 1. Agents

AI that:

* Thinks step-by-step
* Uses tools

---

### 2. Tools Concept

Examples:

* Read file
* Search code
* Run code

---

## 🛠 Tools

* LangGraph
* AutoGen

---

## 🛠 Build This

Add tools like:

* `search_repo()`
* `read_file()`
* `run_code()`

---

## 🧪 Example

User:

> “Fix bug in login”

Agent:

1. Searches login code
2. Reads file
3. Finds issue
4. Suggests fix

---

## 🧠 Big Shift:

👉 From chatbot → intelligent assistant

---

# 🛠 PHASE 5 — Code Fixing System (Weeks 9–10)

## 🎯 Goal:

Make AI **detect + fix issues**

---

## 🧠 What to Learn

### Static Analysis

* Tools that detect errors

---

## 🛠 Tools

* Pylint
* ESLint

---

## 🛠 Build This

1. Run linter on repo
2. Capture errors
3. Send to LLM
4. Generate fixes

---

## 🧪 Output Example

```
Issue: unused variable
Fix: remove line 42
```

---

# 🧪 PHASE 6 — UI (Week 11)

## 🎯 Goal:

Make your system usable

---

## 🛠 Tool

* Streamlit

---

## 🛠 Build Interface

Features:

* Input GitHub repo link
* Chat with repo
* Show suggestions

---

## 🧠 Result:

Now it looks like a real product

---

# 🧩 FINAL SYSTEM (You Built This!)

```
User → UI
        ↓
     Agent
        ↓
 Repo Reader
        ↓
  Vector DB (FAISS)
        ↓
     LLM (Ollama)
        ↓
 Tools (lint, run, search)
```

---

# 📅 FULL TIMELINE (Realistic)

| Phase        | Time    |
| ------------ | ------- |
| Basics       | 2 weeks |
| LLM          | 1 week  |
| Repo reading | 1 week  |
| RAG          | 2 weeks |
| Agent        | 2 weeks |
| Fix system   | 2 weeks |
| UI           | 1 week  |

👉 Total: **~10–12 weeks**

---

# ⚠️ Common Mistakes (Avoid These)

* Jumping to agents too early
* Not understanding GitHub structure
* Skipping embeddings
* Trying huge repos first

---

# 🚀 What You Should Do NEXT

Start with THIS today:

### Step 1:

Install Python + Git

### Step 2:

Write a script:

```python
import os

for root, dirs, files in os.walk("repo"):
    for file in files:
        if file.endswith(".py"):
            print(file)
```

---

