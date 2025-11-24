import requests
from config import get_pdf_engine

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


class Client:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }

    def chat(
        self,
        messages: list[dict],
        model: str,
        system: str | None = None,
        use_file_parser: bool = False,
    ) -> str:
        """
        Send a chat completion request.

        Args:
            messages: List of message dicts
            model: Model identifier
            system: Optional system prompt
            use_file_parser: Whether to include file-parser plugin

        Returns:
            The assistant's response text
        """
        payload = {
            "model": model,
            "messages": messages,
        }

        if system:
            # Prepend system message
            payload["messages"] = [{"role": "system", "content": system}] + messages

        if use_file_parser:
            payload["plugins"] = [
                {
                    "id": "file-parser",
                    "pdf": {"engine": get_pdf_engine()},
                }
            ]

        response = requests.post(OPENROUTER_URL, headers=self.headers, json=payload)

        if not response.ok:
            print(f"API Error: {response.status_code}")
            print(response.text)
            response.raise_for_status()

        data = response.json()
        if "choices" not in data:
            print(f"Unexpected response: {data}")
            raise ValueError("No choices in response")
        return data["choices"][0]["message"]["content"]
