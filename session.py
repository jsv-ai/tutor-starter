from client import Client
from context import Context
from config import get_tutor_model


def get_tutor_response(ctx: Context, client: Client, model: str | None = None) -> str:
    """
    Get the tutor's response based on current context.

    Args:
        ctx: The conversation context
        client: Client instance
        model: Model to use for tutoring (defaults to config)

    Returns:
        The tutor's response text
    """
    if model is None:
        model = get_tutor_model()

    system_prompt, messages = ctx.to_api_format()

    return client.chat(
        messages=messages,
        model=model,
        system=system_prompt,
    )


def run_cli_session(ctx: Context, client: Client, model: str | None = None) -> None:
    """
    Run an interactive CLI tutoring session.

    Args:
        ctx: The conversation context (with problem and solution already set)
        client: Client instance
        model: Model to use for tutoring (defaults to config)
    """
    if model is None:
        model = get_tutor_model()

    print("\n" + "=" * 60)
    print("TUTORING SESSION STARTED")
    print("Type 'quit' or 'exit' to end the session")
    print("=" * 60 + "\n")

    # Initial greeting from tutor
    ctx.add_user_message("Hi, I need help with this problem.")
    response = get_tutor_response(ctx, client, model)
    ctx.add_assistant_message(response)
    print(f"Tutor: {response}\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEnding session...")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit"):
            print("Ending session. Good luck with your studies!")
            break

        ctx.add_user_message(user_input)
        response = get_tutor_response(ctx, client, model)
        ctx.add_assistant_message(response)
        print(f"\nTutor: {response}\n")
