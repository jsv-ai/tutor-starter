import yaml
from pathlib import Path

_CONFIG_FILE = Path(__file__).parent / "config.yaml"
_config: dict | None = None


def _load_config() -> dict:
    global _config
    if _config is None:
        with open(_CONFIG_FILE) as f:
            _config = yaml.safe_load(f)
    return _config


def get_solver_model() -> str:
    return _load_config()["models"]["solver"]


def get_extractor_model() -> str:
    return _load_config()["models"]["extractor"]


def get_tutor_model() -> str:
    return _load_config()["models"]["tutor"]


def get_pdf_engine() -> str:
    return _load_config()["pdf"]["engine"]
