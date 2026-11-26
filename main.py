# Write the make.fun contest entry and report its character count.
import os
from pathlib import Path


TEXT = "I'm out with a migraine. I just told the microwave to use its inside voice."


if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes((TEXT + "\n").encode("utf-8"))
    print(len(TEXT))
