import os
text = "Out of office until Jan 2. If it's urgent, please panic quietly and email me again in the new year."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    open(path, "w").write(text)
except OSError:
    open("entry.txt", "w").write(text)
print(text)
