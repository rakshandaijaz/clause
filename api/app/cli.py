from app.services.agent1 import ClauseAgent


def main() -> None:
    clause_agent = ClauseAgent()

    try:
        # thread_id=input("converstion name")
        print("Clause AI Assistant")
        print("Type 'new' to reset conversation.")
        print("Type 'bye' to exit.\n")

        while True:
            query = input("You: ").strip()

            if not query:
                continue

            if query.lower() in {"quit", "bye", "exit"}:
                break

            if query.lower() == "new":
                clause_agent.reset_memory()
                print("AI: New conversation started.\n")
                continue

            print("AI: ", end="", flush=True)

            for chunk in clause_agent.ask(question=query):
                print(chunk, end="", flush=True)

            print("\n")

    except (KeyboardInterrupt, EOFError):
        print("\nConversation ended.")

    finally:
        clause_agent.close()


if __name__ == "__main__":
    main()
