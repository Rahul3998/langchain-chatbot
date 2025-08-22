
from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
import os

def main():
    print("LangChain Chatbot (Starter)")
    llm = ChatOpenAI(model="gpt-3.5-turbo", openai_api_key=os.getenv("OPENAI_API_KEY"))
    template = ChatPromptTemplate.from_template("You are a helpful assistant. User says: {question}")
    while True:
        question = input("You: ")
        if question.lower() in ["exit", "quit"]:
            break
        response = llm(template.format_messages(question=question))
        print("Bot:", response.content)

if __name__ == "__main__":
    main()
