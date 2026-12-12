"""Pitch Your Worst Side Project entry: writes one pitch to /output/entry.txt."""

import os

ENTRY = (
    "Meet ToasterOps: 14 microservices, Kafka and an AI on-call agent negotiate "
    "with your toaster, page you at 3am, and file a postmortem when toast burns."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
