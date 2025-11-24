from prompts import get_tutor_system_prompt


class Context:
    """
    Manages the conversation context for a tutoring session.

    Wraps the messages array and handles system prompt construction.
    Designed to be API-agnostic so it can work with CLI or future web frontend.
    """

    def __init__(self, problem_text: str, solution: str):
        self.problem_text = problem_text
        self.solution = solution
        self.messages: list[dict] = []
        self._system_prompt = get_tutor_system_prompt(problem_text, solution)

    @property
    def system_prompt(self) -> str:
        return self._system_prompt

    def add_user_message(self, content: str) -> None:
        self.messages.append({"role": "user", "content": content})

    def add_assistant_message(self, content: str) -> None:
        self.messages.append({"role": "assistant", "content": content})

    def get_messages(self) -> list[dict]:
        """Returns a copy of the messages for API calls."""
        return list(self.messages)

    def to_api_format(self) -> tuple[str, list[dict]]:
        """Returns (system_prompt, messages) tuple for API calls."""
        return self.system_prompt, self.get_messages()
