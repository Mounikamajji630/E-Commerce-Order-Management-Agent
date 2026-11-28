from agent import chat_with_agent

print("====================================")
print(" E-COMMERCE ORDER MANAGEMENT AGENT")
print("====================================")
print("Type 'exit' to stop the chatbot.")

while True:
    question = input("\nCustomer: ")

    if question.lower() == "exit":
        print("Thank you for using our service!")
        break

    try:
        answer = chat_with_agent(question)
        print("\nAI Agent:", answer)

    except Exception as error:
        print("\nError:", error)