# 🤖 AI Friend Chatbot | Local LLM Chatbot with Memory using Ollama & Python

A human-like AI chatbot built using **Python**, **Ollama**, and **Gemma/Phi-3** that remembers previous conversations, understands context, automatically matches the user's language (English, Hindi, Hinglish), performs self-reflection before replying, and even sends funny messages when the user goes idle.

Unlike a basic chatbot, this project simulates a close friend by maintaining conversation history, improving its own responses, and generating natural human-like conversations completely **offline** using local Large Language Models (LLMs).

---

## 🚀 Features

* 🧠 Persistent conversation memory (JSON chat history)
* 💬 Human-like personality
* 🤝 Context-aware conversations
* 😂 Funny, teasing and playful responses
* 🌐 Automatic language detection (English, Hindi & Hinglish)
* 🔄 Self-reflection before sending replies
* ⏳ Idle message system (automatically messages after inactivity)
* 💾 Automatic chat history saving
* 🖥️ Runs completely offline using Ollama
* ⚡ Lightweight terminal interface
* 🔌 Easy to switch between Gemma, Phi-3, Llama 3 and other Ollama models

---

# Demo

```
You: Hi

Friend: Finally! I thought you forgot me. 😒😂

You: I had a long day.

Friend: Hmm... sounds like someone deserves coffee and bad jokes. Which one first? ☕😂

You: explain more

Friend: Sure! (Understands previous context automatically...)
```

---

# Technologies Used

* Python
* Ollama
* Gemma 2B
* Phi-3 Mini
* Local LLMs
* Requests
* JSON
* Threading

---

# Project Structure

```
.
│── chat.py
│── chat_history.json
│── README.md
```

---

# Installation

## 1. Clone the repository

```bash
git clone https://github.com/yourusername/ai-friend-chatbot.git

cd ai-friend-chatbot
```

## 2. Install Python packages

```bash
pip install requests
```

## 3. Install Ollama

Download from

https://ollama.com

---

## 4. Pull a model

```bash
ollama pull gemma:2b
```

or

```bash
ollama pull phi3:mini
```

---

## 5. Start Ollama

```bash
ollama serve
```

---

## 6. Run

```bash
python chat.py
```

---

# How It Works

1. Loads previous chat history.
2. Sends the conversation to the local LLM.
3. Generates a draft response.
4. Performs self-reflection to improve the response.
5. Saves the conversation automatically.
6. Detects inactivity and sends a playful follow-up message.

---

# Why This Project?

Many chatbot projects only generate replies.

This project goes a step further by implementing:

* Long-term memory
* Context awareness
* Response refinement (self-reflection)
* Idle conversation initiation
* Human-like personality
* Offline execution with local AI models

These features make the chatbot feel much more natural and conversational.

---

# Future Improvements

* Voice conversation
* Text-to-Speech (TTS)
* Speech Recognition (STT)
* Emotion detection
* Multiple personalities
* GUI version
* RAG (Retrieval-Augmented Generation)
* PDF Chat
* Image understanding
* Web search
* Agentic AI capabilities

---

# Keywords

AI Chatbot, Local AI Chatbot, Python Chatbot, Ollama Chatbot, Gemma Chatbot, Phi-3 Chatbot, LLM Project, Artificial Intelligence, Offline Chatbot, Human-like Chatbot, Conversational AI, Memory Chatbot, Context Aware AI, AI Assistant, AI Friend, Terminal Chatbot, Open Source AI, Local Large Language Model, Self Reflection LLM, AI with Memory.

---

# Contributing

Contributions are welcome.

Feel free to fork the repository, create a new branch, and submit a pull request.

---

⭐ If you found this project useful, consider giving it a star!
