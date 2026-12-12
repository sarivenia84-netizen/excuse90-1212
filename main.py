ENTRY_LINE = "Got stuck in a revolving door that flagged my shoes as 'too confident for the premises.'"


def write_entry(output_dir=None):
    """Write ENTRY_LINE plus a newline to entry.txt, with a read-back self-check.

    Args:
        output_dir: Directory to write entry.txt to. Defaults to MAKEFUN_OUTPUT_DIR env
                  variable or './' if unset.

    Returns:
        The path to the written entry.txt file.

    Raises:
        ValueError: If the written content does not exactly match ENTRY_LINE + "\n".
    """
    import os

    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./")

    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")

    # Write ENTRY_LINE + newline
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")

    # Read back and self-check
    with open(entry_path, "r", encoding="utf-8") as f:
        content = f.read()

    if content != ENTRY_LINE + "\n":
        raise ValueError(
            f"Written content mismatch: expected '{ENTRY_LINE + chr(10)}' but got '{content}'"
        )

    return entry_path


def main():
    entry_path = write_entry()
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()