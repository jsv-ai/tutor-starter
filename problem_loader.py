import base64
import mimetypes
from pathlib import Path


def encode_file_to_base64(file_path: str) -> str:
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def get_mime_type(file_path: str) -> str:
    mime_type, _ = mimetypes.guess_type(file_path)
    if mime_type is None:
        ext = Path(file_path).suffix.lower()
        mime_map = {
            ".pdf": "application/pdf",
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".gif": "image/gif",
            ".webp": "image/webp",
            ".txt": "text/plain",
        }
        mime_type = mime_map.get(ext, "application/octet-stream")
    return mime_type


def is_image(mime_type: str) -> bool:
    return mime_type.startswith("image/")


def load_problem(file_path: str) -> list[dict]:
    """
    Load a problem from a file and return content blocks for the API.

    Supports: PDF, images (png, jpg, gif, webp), and text files.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Problem file not found: {file_path}")

    mime_type = get_mime_type(file_path)

    # Text files: just read the content directly
    if mime_type == "text/plain":
        text_content = path.read_text()
        return [{"type": "text", "text": text_content}]

    base64_data = encode_file_to_base64(file_path)
    data_url = f"data:{mime_type};base64,{base64_data}"

    # Images: use standard OpenAI image_url format
    if is_image(mime_type):
        return [
            {
                "type": "image_url",
                "image_url": {"url": data_url},
            }
        ]

    # PDFs: use OpenRouter's file format
    return [
        {
            "type": "file",
            "file": {
                "filename": path.name,
                "file_data": data_url,
            }
        }
    ]
