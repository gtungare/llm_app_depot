"""AI Medical Imaging Agent

Analyses medical images (X-ray, MRI, CT) and explains findings. Educational use only.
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
