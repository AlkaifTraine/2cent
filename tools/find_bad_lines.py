import json, sys
path = "logs/fills.log"
bad = []
with open(path, "rb") as f:
    raw = f.read()
try:
    text = raw.decode("utf-8")
except Exception:
    # try with common alternative encodings
    try: text = raw.decode("utf-8-sig")
    except Exception:
        try: text = raw.decode("latin-1")
        except Exception:
            print("failed to decode file with utf-8/utf-8-sig/latin-1")
            sys.exit(1)

for i,line in enumerate(text.splitlines(), start=1):
    s=line.strip()
    if not s: continue
    try:
        json.loads(s)
    except Exception as e:
        bad.append((i, s[:200], str(e)))

print("Bad lines:", len(bad))
for i,s,err in bad[:50]:
    print(f"line {i}: {err} --> {s}")
