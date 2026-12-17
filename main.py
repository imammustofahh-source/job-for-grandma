import os

ENTRY = "I'm a prompt engineer, Grandma: I politely argue with a robot all day until it does my homework correctly."

try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    os.makedirs("./output", exist_ok=True)
    with open("./output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

print(ENTRY)
