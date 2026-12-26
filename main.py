import os

TEXT = "I flipped inside out on the train platform because you looked at your watch, not me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    content = str(TEXT) + chr(10)
    line = content.strip()
    if not (1 <= len(content) <= 200 and len(line) > 0):
        raise ValueError("Invalid output content")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(path)
    print(len(content))

if __name__ == "__main__":
    main()