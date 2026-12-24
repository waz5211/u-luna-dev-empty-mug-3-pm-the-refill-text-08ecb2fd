import os

TEXT = "This is a hostage text from your mug: demands are one 3 p.m. refill, no decaf, and evicting the pen that's been living in me since Monday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
