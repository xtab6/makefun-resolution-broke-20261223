import os

LINE = (
    "My resolution was no online shopping in January; at 12:09 a.m. "
    "I bought a budget planner with express shipping, because saving "
    "money couldn't wait."
)


def main():
    os.makedirs("/output", exist_ok=True)
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
