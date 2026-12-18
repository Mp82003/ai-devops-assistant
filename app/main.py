from app.ai.agent import ask_devops_agent


def main():
    print("\n================================")
    print("      AI DEVOPS ASSISTANT")
    print("================================")
    print("Type your DevOps question below.")
    print("Type 'exit' or 'quit' to close.\n")

    api_confirmed = False

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ("exit", "quit"):
                print("Assistant: Goodbye!")
                break

            if not user_input:
                print("Assistant: Please enter a question.")
                continue

            if not api_confirmed:
                confirm = input(
                    "This query may incur OpenAI API charges. Continue? (y/n): "
                ).strip().lower()

                if confirm != "y":
                    print("Assistant: API request cancelled.")
                    continue

                api_confirmed = True

            print("\nAssistant: Thinking...\n")
            response = ask_devops_agent(user_input)
            print(f"Assistant: {response}\n")

        except KeyboardInterrupt:
            print("\nAssistant: Goodbye!")
            break

        except Exception as error:
            print(f"Assistant: Something went wrong: {error}\n")


if __name__ == "__main__":
    main()
