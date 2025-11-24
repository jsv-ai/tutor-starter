# Tutor

A CLI app for Socratic tutoring. Upload a problem (PDF, image, or text), get a reference solution generated, then have a guided tutoring session.

## Setup

```bash
pip install -r requirements.txt
echo "OPENROUTER_API_KEY=your_key" > .env
```

## Usage

```bash
python tutor.py problem.pdf
python tutor.py screenshot.png
python tutor.py problem.txt
```

## Configuration

Edit `config.yaml` to change models:

```yaml
models:
  solver: "anthropic/claude-haiku-4-5"    # generates the solution
  extractor: "anthropic/claude-haiku-4-5" # extracts problem text
  tutor: "anthropic/claude-haiku-4-5"     # runs the tutoring session

pdf:
  engine: "pdf-text"  # "pdf-text" (free) or "mistral-ocr" ($2/1000 pages)
```

Edit `prompts.yaml` to customize prompts.

## How it works

1. Problem file is base64 encoded and sent to OpenRouter
2. OpenRouter's file-parser plugin extracts text (for PDFs/images)
3. Solver model generates a step-by-step reference solution
4. Tutoring session starts with the solution in the system prompt
5. Tutor guides student Socratically without revealing the answer directly
