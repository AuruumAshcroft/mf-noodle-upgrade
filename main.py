"""One Instant Noodle Pack, One Genius Upgrade.

make.fun bounty entry. Writes the single best real-world upgrade
for instant noodles to /output/entry.txt.

Standard library only. Deterministic. No network, no randomness.
"""

import os

ENTRY = (
    "Lower a soft-boiled egg with a jammy golden yolk into the steaming "
    "noodles and watch it ooze into a rich, silky, restaurant-grade broth."
)

MAX_CHARS = 180


def main():
    # Pre-flight validation: fail fast on an empty or over-long entry.
    if not ENTRY.strip():
        raise SystemExit("entry line is empty")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
        )

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Post-write read-back verification: confirm the file on disk
    # is byte-identical to what we intended to write.
    with open(out_path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != ENTRY + "\n":
        raise SystemExit(
            f"read-back mismatch: {out_path} does not contain the entry"
        )

    print(f"Wrote {len(ENTRY)}-char entry to {out_path}")
    print(f"Entry: {ENTRY}")


if __name__ == "__main__":
    main()
