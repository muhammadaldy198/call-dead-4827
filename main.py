import pathlib


TEXT = "ERR_CALL/BATTERY_1_PERCENT: the call will now be continued by shouting."


def save_entry(path="/output/entry.txt"):
    dest = pathlib.Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    save_entry()
