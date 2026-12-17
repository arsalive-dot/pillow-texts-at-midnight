import os

ENTRY = (
    "Stop rehearsing tomorrow's argument into my seam — I've heard you "
    "win it six times tonight, and you still owe me a wash."
)


def main():
    assert 1 <= len(ENTRY) <= 140 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
