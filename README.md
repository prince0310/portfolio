# Portfolio AI Assistant

An AI-powered portfolio assistant built using LangChain, Gemini, FAISS, and Streamlit. The assistant can answer questions about my background, skills, projects, achievements, and professional experience using Retrieval-Augmented Generation (RAG).

## Features

* AI-powered portfolio chatbot
* Retrieval-Augmented Generation (RAG)
* Semantic search using vector embeddings
* Gemini-powered responses
* FAISS vector database for efficient retrieval
* Modular code structure for scalability
* Streamlit-based user interface

## Tech Stack

* Python
* LangChain
* Google Gemini API
* FAISS
* HuggingFace Embeddings
* Streamlit
* Sentence Transformers

## Project Structure

```text
portfolio-ai/
│
├── app.py
│
├── knowledge_base/
│   ├── about_me.md
│   ├── achievements.md
│   ├── contact.md
│   ├── experience.md
│   ├── projects.md
│   └── skills.md
│
├── vectorstore/
│
├── src/
│   ├── ingest.py
│   ├── retriever.py
│   ├── llm.py
│   └── rag.py
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Architecture

```text
User Question
      ↓
Retriever
      ↓
FAISS Vector Search
      ↓
Relevant Portfolio Context
      ↓
Gemini LLM
      ↓
Generated Answer
```

## How It Works

1. Portfolio information is stored as markdown documents.
2. Documents are loaded and split into chunks.
3. Chunks are converted into embeddings.
4. Embeddings are stored in a FAISS vector database.
5. User queries are converted into embeddings and matched against relevant portfolio content.
6. Retrieved context is passed to Gemini.
7. Gemini generates a context-aware response.

## Setup

### Clone Repository

```bash
git clone <repository-url>
cd portfolio-ai
```

### Create Virtual Environment

```bash
py -3.11 -m venv venv
```

### Activate Environment

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
```

### Create Vector Database

```bash
python src/ingest.py
```

### Run Application

```bash
streamlit run app.py
```

## Example Questions

* Tell me about Prince Kumar.
* What projects has Prince worked on?
* What are Prince's AI and Machine Learning skills?
* What experience does Prince have in Computer Vision?
* Tell me about Prince's drone-related work.
* What are Prince's achievements?

## Future Improvements

* Chat history and memory
* Resume upload support
* GitHub profile integration
* Project screenshots and demos
* Source citations in responses
* Multi-model support (Gemini, Groq, OpenAI)

## Author

Prince Kumar

Machine Learning Engineer | Computer Vision Engineer

Interests:

* Computer Vision
* Deep Learning
* Vision-Language-Action Models
* Autonomous Drones
* Generative AI
