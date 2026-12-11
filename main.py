"""Write the dying laptop's one-line last words to /output/entry.txt."""

import os

# Structure: a tender farewell to the charger, then the betrayal twist --
# the final watts go to an unrequested update restart instead of survival.
LINE = (
    "Tell my charger I loved her, because at 1% "
    "I'm restarting for an update nobody asked for."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
