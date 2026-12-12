import pathlib
import tempfile

import main


def test_gate_shape():
    line = main.TEXT
    assert 1 <= len(line) <= 180
    assert line.strip()
    assert len(line.split()) <= 25
    assert line.count(".") == 1
    assert line.startswith("ERR_CALL/")


def test_forbidden_clusters_absent():
    low = main.TEXT.lower()
    for word in ("tote", "vacuum", "sock", "receipt", "grater", "knuckle", "glue", "jeans", "pocket", "dashboard", "milk", "hallway"):
        assert word not in low


def test_write_roundtrip():
    with tempfile.TemporaryDirectory() as tmp:
        dest = pathlib.Path(tmp) / "entry.txt"
        main.save_entry(dest)
        assert dest.read_text(encoding="utf-8") == main.TEXT + "\n"


if __name__ == "__main__":
    test_gate_shape()
    test_forbidden_clusters_absent()
    test_write_roundtrip()
    print("test_main ok")
