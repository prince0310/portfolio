# Question
#    ↓
# Retriever
#    ↓
# Prompt
#    ↓
# Gemini
#    ↓
# Answer

from src.retriever import get_retriever
from src.llm import get_llm


def ask_question(question):

    retriever = get_retriever()

    results = retriever.invoke(question)

    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    prompt = f"""
            You are Prince Kumar's AI portfolio assistant.

            Answer only using the provided context.

            Context:
            {context}

            Question:
            {question}
            """

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content