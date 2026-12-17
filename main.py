#!/usr/bin/env python3
"""
Batch: heartbeat 2026-12-17 07:21 WIB.Fastest CSV Dedupe Sprint in Node (make.fun).

Writes ONE text (at most 1000 characters, English, no trailing newline)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt, else ./output/entry.txt).
Original candidates are scored on the published judge criteria:
on-subject specificity, the required elements, a concrete detail or
twist, and quotable length. Deterministic: fixed strings and fixed
arithmetic only, no randomness, no network, no clock.
"""
import os

CANDIDATES = ["// main.mjs — CSV dedupe: header once, exact duplicate rows removed,\n// first occurrence kept in order, rows compared as whole lines.\nimport {readFileSync,writeFileSync,readdirSync} from 'node:fs';\nconst id=readdirSync('/input').find(f=>f.endsWith('.in')).slice(0,-3);\nlet lines=readFileSync(`/input/${id}.in`,'utf8').split('\\n');\nif(lines.at(-1)==='')lines.pop(); // ignore one trailing empty line\nconst seen=new Set(),out=[];\nfor(const raw of lines){\n  const line=raw.endsWith('\\r')?raw.slice(0,-1):raw;\n  if(!seen.has(line)){seen.add(line);out.push(line)}\n}\nwriteFileSync(`/output/${id}.out`,out.join('\\n')+(out.length?'\\n':''));", "// main.mjs dedupe\nimport{readFileSync,writeFileSync}from'node:fs';\nconst a=readFileSync('/input/x.in','utf8').split('\\n');\nwriteFileSync('/output/x.out',[...new Set(a)].join('\\n'));"]

MARKERS = ['Set', '/input/', '/output/', 'main.mjs']
CAP = 1000


def score(line):
    low = line.lower()
    s = 0
    if 1 <= len(line) <= CAP and line.strip():
        s += 4
    s += 5 * sum(1 for m in MARKERS if m.lower() in low)
    if CAP > 200:
        s += min(12, len(line) // 55)
    elif 70 <= len(line) <= 170:
        s += 4
    elif len(line) <= CAP:
        s += 2
    if line.endswith((".", "!")):
        s += 1
    if ":" in line or "\n" in line:
        s += 2
    return s


def pick_best():
    return sorted(CANDIDATES, key=lambda c: (-score(c), len(c), c))[0]


def main():
    line = pick_best()
    assert 1 <= len(line) <= CAP, len(line)
    assert line.strip() and not line.endswith("\n")
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(
            os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        assert f.read() == data, "read-back mismatch"
    print(line)
    print(len(line), "chars,", len(line.split()), "words, score", score(line))


if __name__ == "__main__":
    main()
