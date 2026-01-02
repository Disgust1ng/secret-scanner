import os
import re

root = "."

pattern = re.compile(r"password\s*=")

for dirpath, dirnames, filenames in os.walk(root):
    for filename in filenames:
        path = os.path.join(dirpath, filename)

        try:
            with open(path, "r") as f:
                for line_number, line in enumerate(f, start=1):
                    if pattern.search(line):
                        print(f"[!] {path}:{line_number} → {line.strip()}")
        except:
            pass