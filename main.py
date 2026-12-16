import os

TEXT = "It's me, your balance: $412.08. I watched you buy a $189 brass telescope at 2:07 a.m. and said nothing. Rent ($950) lands in 6 hours. Your landlord asked what it is for."
CAP = 179

assert TEXT.isascii(), "entry must be ASCII"
assert len(TEXT) <= CAP, f"entry is {len(TEXT)} chars, cap is {CAP}"
assert "\n" not in TEXT, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii", newline="") as f:
    f.write(TEXT)

with open("/output/entry.txt", "r", encoding="ascii", newline="") as f:
    assert f.read() == TEXT, "round-trip mismatch"

print(TEXT)
print(f"{len(TEXT)} chars, {len(TEXT.encode('ascii'))} bytes, cap {CAP}")
