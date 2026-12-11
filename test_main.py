import os
import main

os.makedirs("/output", exist_ok=True)
main.main()
with open("/output/entry.txt", encoding="utf-8") as fh:
    text = fh.read()
assert text == main.TEXT
assert 1 <= len(text) <= 1000, len(text)
for banned in ("steep", "threads", "roller", "blotter", "crush", "two-stage", "stage 1", "stage 2", "maceration"):
    assert banned not in text.lower(), banned
assert "Patch-test" in text
assert "Neat-accord" in text
assert "no alcohol yet" in text
assert "never wear the neat accord" in text
print("OK", len(text), "chars")
