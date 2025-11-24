#!/usr/bin/env python3
"""
Tutor CLI - Upload a problem, get a tutoring session.

Usage:
    python tutor.py problem.pdf
    python tutor.py screenshot.png
    python tutor.py problem.txt
"""

import sys
import os
from dotenv import load_dotenv

from client import Client
from problem_loader import load_problem
from solver import generate_solution, extract_problem_text
from context import Context
from session import run_cli_session


def main():
    load_dotenv()

    if len(sys.argv) < 2:
        print("Usage: python tutor.py <problem_file>")
        print("Supported formats: PDF, PNG, JPG, TXT")
        sys.exit(1)

    problem_file = sys.argv[1]

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        print("Error: OPENROUTER_API_KEY not found in environment")
        print("Create a .env file with: OPENROUTER_API_KEY=your_key_here")
        sys.exit(1)

    # Load the problem file
    print(f"Loading problem from: {problem_file}")
    try:
        problem_content = load_problem(problem_file)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)

    client = Client(api_key)

    # Extract problem text (for the system prompt)
    print("Extracting problem text...")
    problem_text = extract_problem_text(problem_content, client)

    # Generate the reference solution
    print("Generating reference solution (this may take a moment)...")
    solution = generate_solution(problem_content, client)

    print("\n--- Reference Solution (for your info) ---")
    print(solution)
    print("--- End Solution ---\n")

    # Create context and start session
    ctx = Context(problem_text, solution)
    run_cli_session(ctx, client)


if __name__ == "__main__":
    main()
