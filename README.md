![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic%20AI-purple)
![LangSmith](https://img.shields.io/badge/LangSmith-Observability-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

# Agentic AI Blog Generator

An **Agentic AI system** that generates SEO-friendly blogs using a **structured decision flow**, built with **LangGraph**, **FastAPI**, and **Groq LLM**.

Unlike single-prompt chatbots, this project is designed as a **state-driven AI system** with routing, observability, and extensibility.

---

## ✨ Key Features

- SEO-optimized blog title generation  
- Full Markdown blog content generation  
- Language-based routing logic  
- Automatic translation support  
  - Hindi  
  - French  
  - Spanish  
  - Telugu  
- Observable agent execution using **LangSmith**  
- REST API interface using **FastAPI**  
- Tested using **Postman**

---

## 🧠 System Design (High Level)

The AI follows a **graph-based execution flow**:

```

START
↓
Title Creation
↓
Content Generation
↓
Route Decision
├── Translate (if non-English)
└── End

```

Routing is handled dynamically based on the requested language, making the system easy to extend with new behaviors or steps.

---

## 🛠 Tech Stack

| Category | Technology |
|--------|------------|
| Language | Python |
| AI Orchestration | LangGraph |
| LLM | Groq (LLaMA 3.x) |
| Backend API | FastAPI |
| Observability | LangSmith |
| API Testing | Postman |

---

## 📁 Project Structure

```

src/
├── graphs/
│   └── graph_builder.py     # LangGraph flow definition
├── nodes/
│   └── blog_node.py         # Agent logic (title, content, routing, translation)
├── states/
│   └── blogstate.py         # Shared state schema
├── llms/
│   └── groqllm.py           # Groq LLM configuration
app.py                       # FastAPI entry point
langgraph.json               # LangGraph Studio config

````

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/venkateshreddy-code/agentic-ai-blog-generator.git
cd agentic-ai-blog-generator
````

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

### 5️⃣ Run the Application

```bash
uvicorn app:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

---

## 📡 API Usage

### Endpoint

```
POST /blogs
```

### Request Body

```json
{
  "topic": "Agentic AI",
  "current_language": "french"
}
```

### Example Response

```json
{
  "data": {
    "topic": "Agentic AI",
    "current_language": "french",
    "blog": {
      "title": "Understanding Agentic AI",
      "content": "..."
    }
  }
}
```

---

## 🔍 Observability with LangSmith

The project integrates **LangSmith** to trace:

* Node execution order
* Routing decisions
* Inputs and outputs at each step

This makes debugging and testing AI workflows much easier as the system grows.

---

## 💡 Why This Project

This project focuses on:

* **Clean AI architecture**
* **Decision-based execution**
* **Maintainable backend design**
* **Production-style observability**

It demonstrates how modern AI systems are built beyond simple prompt usage.

---

## 🔮 Future Improvements

* Add more languages
* Support custom writing styles
* Add a frontend UI
* Persist generated blogs

---

## 👤 Author

**Venkatesh Reddy**
Graduate Student – Computer Science
Interested in AI Engineering, Backend Systems, and Full-Stack Development

---

## ⭐ If you find this useful

Feel free to star ⭐ the repository.

```

