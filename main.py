"""One line: the funniest reason for running late today."""

import os

REASON = (
    "I'm late because my cat sat on my keys, then looked at me like the "
    "door was a subscription I forgot to renew."
)


def main() -> None:
    assert 1 <= len(REASON) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REASON + "\n")
    print(REASON)


if __name__ == "__main__":
    main()
