import os

TEXT = "The backup job ran every night at 2 a.m. for four years; last night it ran for the first time, because the previous four years it had been backing up an empty folder."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
