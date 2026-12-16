"""AI Data Analysis Agent

Ask questions about a CSV or Excel file in plain English and get analysis back.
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
