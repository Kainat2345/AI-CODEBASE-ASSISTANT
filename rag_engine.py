from langchain_google_genai import ChatGoogleGenerativeAI

def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        temperature=0.3
    )


def generate_answer(llm, question, docs):

    print("Retrieved docs:", len(docs))

    context = "\n\n".join([d.page_content for d in docs])

    print("Context length:", len(context))

    prompt = f"""
You are a code assistant.

Context from repository:
{context}

Question:
{question}

Give a clear and technical answer based only on the code.
"""

    response = llm.invoke(prompt)

    print("LLM response received")

    return response.content