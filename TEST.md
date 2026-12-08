# How this entry was checked

## Compile

```bash
python3 -m py_compile main.py
```

Finishes silently, with no errors.

## Run twice, compare bytes

```bash
rm -rf /tmp/out-captcha-1 /tmp/out-captcha-2
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-captcha-1 python3 main.py
PYTHONDONTWRITEBYTECODE=1 MAKEFUN_OUTPUT_DIR=/tmp/out-captcha-2 python3 main.py
cmp /tmp/out-captcha-1/entry.txt /tmp/out-captcha-2/entry.txt
```

`cmp` stays quiet: the two outputs are byte-identical. `main.py`
writes a fixed string only — no clock, no random numbers, no
downloads — so the same source always yields the same text.

## Read-back validation

`main.py` reads `entry.txt` back after writing it and checks the
bytes match the line it meant to write, failing loudly on any
mismatch, so a truncated or altered write can never pass silently.

## Gate

```bash
python3 -c "t=open('/tmp/out-captcha-1/entry.txt',encoding='utf-8').read(); print(len(t), repr(t))"
wc -c /tmp/out-captcha-1/entry.txt
```

The entry is one line, 146 characters, inside the required 1–200
character range, with no trailing newline.
