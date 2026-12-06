import os

# DO NOT TOUCH - the joke lives here now.
def vibe_check():
    return "Vibe: a 12-line main.py where vibe_check holds one sentence, DO NOT TOUCH guards it, and README frames it like a receipt for $1.18 nobody paid."
def main():
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(vibe_check())
    os.chmod(path, 0o644)
if __name__ == "__main__":
    main()
