import os

# Friday deploy one-liner, first draft after team review: haunted house kept.
ENTRY = "Deploying on Friday is just scheduling a haunted house: everything worked in staging, and now the logs are whispering my name."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
