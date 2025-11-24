from client import Client
from prompts import get_solver_system_prompt, get_solver_user_prompt, get_extract_user_prompt
from config import get_solver_model, get_extractor_model


def generate_solution(
    problem_content: list[dict],
    client: Client,
    model: str | None = None,
) -> str:
    """
    Generate a reference solution for a problem.

    Args:
        problem_content: Content blocks from problem_loader (can include files)
        client: Client instance
        model: Model to use for solving (defaults to config)

    Returns:
        The solution text
    """
    if model is None:
        model = get_solver_model()

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": get_solver_user_prompt()},
                *problem_content,
            ],
        }
    ]

    return client.chat(
        messages=messages,
        model=model,
        system=get_solver_system_prompt(),
        use_file_parser=True,
    )


def extract_problem_text(
    problem_content: list[dict],
    client: Client,
    model: str | None = None,
) -> str:
    """
    Extract plain text description of the problem for the context.

    This is used so the tutor system prompt has a text version of the problem,
    not just the file reference.
    """
    if model is None:
        model = get_extractor_model()

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": get_extract_user_prompt()},
                *problem_content,
            ],
        }
    ]

    return client.chat(
        messages=messages,
        model=model,
        use_file_parser=True,
    )
