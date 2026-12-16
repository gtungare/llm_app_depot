"""AI Life Insurance Advisor Agent

Collects your details and explains suitable life insurance coverage options.
"""

from dotenv import load_dotenv

load_dotenv()


def run_agent(user_input: str) -> str:
    """Run the agent on one input and return its answer."""
    # TODO: implement the agent
    raise NotImplementedError


def main() -> None:
    user_input = input("> ")
    print(run_agent(user_input))


if __name__ == "__main__":
    main()
