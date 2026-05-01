# 🤖 AI Code Assistant (CLI Agent)

A command-line AI agent powered by Google Gemini that can understand user prompts, invoke tools (functions), and assist with coding-related tasks.

---

## 🚀 Overview

AI Code Assistant is a lightweight CLI-based agent that:
- Accepts natural language prompts
- Uses an LLM (Gemini) to interpret requests
- Dynamically calls predefined functions (tool usage)
- Returns structured and actionable responses

This project demonstrates **LLM integration + function calling + CLI-based agent design**.

---

## ✨ Features

- 💬 Natural language prompt handling  
- 🧠 LLM-powered reasoning using Gemini API  
- 🛠️ Tool/function calling support  
- 🔄 Dynamic response handling with function execution  
- ⚙️ CLI interface with optional verbose debugging  
- 🔐 Environment-based API key management  

---

## 🧠 How It Works

1. User provides a prompt via CLI  
2. Prompt is sent to Gemini model  
3. Model decides:
   - Return direct response OR  
   - Call a function (tool)  
4. If function is called:
   - The agent executes it  
   - Returns structured result  

---

## 🛠️ Tech Stack

| Category        | Technology |
|----------------|-----------|
| Language       | Python |
| LLM            | Google Gemini API |
| CLI Handling   | sys |
| Environment    | python-dotenv |
| Architecture   | Tool-calling agent |

---

## 📦 Project Structure
