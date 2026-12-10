# Entry: range + target tutup + alasan, dalam satu baris.
import os

ENTRY = (
    "BTC besok: $92.400-$94.800, tutup di $93.600 — likuiditas tipis "
    "memicu squeeze naik, tapi seller di $95.000 menahan breakout."
)
LIMIT = 160


def main():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} > {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
