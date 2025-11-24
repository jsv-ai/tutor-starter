import yaml
from pathlib import Path

_PROMPTS_FILE = Path(__file__).parent / "prompts.yaml"
_prompts: dict | None = None


def _load_prompts() -> dict:
    global _prompts
    if _prompts is None:
        with open(_PROMPTS_FILE) as f:
            _prompts = yaml.safe_load(f)
    return _prompts


def get_solver_system_prompt() -> str:
    return _load_prompts()["solver"]["system"]


def get_solver_user_prompt() -> str:
    return _load_prompts()["solver"]["user"]


def get_extract_user_prompt() -> str:
    return _load_prompts()["extract"]["user"]


def get_tutor_system_prompt(problem: str, solution: str) -> str:
    template = _load_prompts()["tutor"]["system"]
    return template.format(problem=problem, solution=solution)
