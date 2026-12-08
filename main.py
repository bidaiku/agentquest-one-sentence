import os

ENTRY = "Let players form five-person guilds with one shared weekly streak that only survives if every member checks in, so teams recruit and remind each other themselves."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
