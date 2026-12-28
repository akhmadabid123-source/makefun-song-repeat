# Song-on-repeat entry.
import os

ENTRY = (
    "Three winters of Mitski's 'Washing Machine Heart' on repeat: "
    "I rewind to 0:42, 'toss your dirty shoes...,' every drive "
    "home because screaming it at red lights is cheaper than therapy."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY + "\n")
