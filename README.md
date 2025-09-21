# Chatbot Agent using LangGraph & Streamlit

A simple AI chatbot agent built with **LangGraph** for state and messaging flow management, integrated with **Streamlit** for frontend UI. It uses Groq LLM model with memory support to engage in conversational sessions.

---

## 🚀 Features

- Conversational AI agent with stateful memory  
- Powered by **Langchain Groq** model ("deepseek-r1-distill-llama-70b") for high-quality responses  
- Uses **LangGraph** to model chat state, nodes, and message workflows  
- Memory persistence via LangGraph’s `MemorySaver` (so past conversation is remembered per thread)  
- Streamlit UI for interactive chat (users can type queries and receive responses live)  

---

## 🛠️ Setup & Installation

1. Clone this repository:  
   ```bash
   git clone https://github.com/sharyark/chatbot_agent.git
   cd chatbot_agent
