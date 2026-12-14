import os

# A tiny holiday: a name, a ritual, one small act of completion.
ENTRY = (
    "National Almost Day: toast everything you nearly did this year — "
    "the unsent email, the half-learned song — then finish one tiny thing."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
