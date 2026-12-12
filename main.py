from pathlib import Path

OPENING_EXCUSE = "Sorry I'm late: my alarm snoozed me, the bus left early out of spite"
PIGEON_DETOUR = "and I still stopped to apologise to a pigeon I startled."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    return ", ".join((OPENING_EXCUSE, PIGEON_DETOUR))


EXCUSE = build_entry()


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
