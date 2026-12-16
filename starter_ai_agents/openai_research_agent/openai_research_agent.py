"""OpenAI Research Agent

A research agent built with the OpenAI Agents SDK that searches and writes reports.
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
