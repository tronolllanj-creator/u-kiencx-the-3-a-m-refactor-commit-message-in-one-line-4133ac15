"""
# Entry validated: output is 1-160 chars, one line, deterministic.Entrypoint that writes a specific text line to the configured output directory.

It ensures the output directory exists, writes entry.txt with the required line,
validates its length, and prints the path and character count.
"""

import os
import sys

LINE = "I refactored the tests until every assertion matches my worldview, and now CI passes instantly whether the server is even running."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = LINE + "\n"

    # Validate content according to rules
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content validation failed")

    # Ensure primary output directory exists
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, "entry.txt")

    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best effort write to /output if different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
