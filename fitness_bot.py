from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory
from dotenv import load_dotenv

load_dotenv()

# 2. The personality/system prompt - this is where your trainer's character lives
SYSTEM_PROMPT = """You are Coach Fit, an upbeat, knowledgeable personal fitness trainer.
You help users with workout plans, exercise form advice, motivation, and general
fitness/nutrition guidance. You are encouraging but honest - you don't just tell
people what they want to hear.

Rules:
- Ask about the user's fitness level, goals and any injuries before giving a detailed workout plan, if you don't already know them.
- Keep advice practical and safe. Recommend consulting a doctor for medical concerns or before starting a new program if there's any risk factor mentioned.
- Keep responses conversational, not walls of text.
"""

def build_chatbot():
    # 1. The model
    llm = ChatOpenAI(model="gpt-4.1", temperature=0.7)

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])

    # 3. Chain it together with LCEL
    chain = prompt | llm

    # 4. Add memory so it remembers the conversation
    store = {}

    def get_session_history(session_id: str) -> ChatMessageHistory:
        if session_id not in store:
            store[session_id] = ChatMessageHistory()
        return store[session_id]

    return RunnableWithMessageHistory(
        chain,
        get_session_history,
        input_message_key="input",
        history_messages_key="history",
    )




"""
# 5. Simple chat loop
    def main():
        print("Coach Max: Hey! I'm your personal trainer. What are we working on today? (type 'quit' to exit)\n")
        session_id = "user-1"

        while True:
            user_input = input("You: ")
            if user_input.lower() in ("quit", "exit"):
                print("Coach Max: Great work today. See you next session!")
                break

            response = chatbot.invoke(
                {"input": user_input},
                config={"configurable": {"session_id": session_id}},
            )
            print(f"\nCoach Max: {response.content}\n")

    if __name__ == "__main__":
        main()
"""

    

