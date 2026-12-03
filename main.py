import json
import os
import re

MOOD_WORD = {
    "happy": "yay",
    "sad": "hug",
    "tired": "nap",
    "anxious": "safe",
    "angry": "vent",
    "excited": "hype",
    "lonely": "alone",
    "bored": "game",
}

WORD_RE = re.compile(r"[^\W_]+", re.UNICODE)


def words(text):
    return WORD_RE.findall(text)


def is_name(word):
    return word != "I" and word[0].isupper()


def names(text):
    return [w for w in words(text) if is_name(w)]


def solve(case):
    name = case["name"]
    mood = case["mood"]
    history = case["history"]
    message = case["message"]

    user_lines = [h[6:] for h in history if h.startswith("user: ")]
    companion_lines = [h[11:] for h in history if h.startswith("companion: ")]

    msg_long = {w.lower() for w in words(message) if len(w) >= 3}
    brought_up = [
        line for line in user_lines
        if any(len(w) >= 3 and w.lower() in msg_long for w in words(line))
    ]
    required = []
    for line in brought_up:
        for n in names(line):
            if n not in required:
                required.append(n)

    reply = name + ", " + MOOD_WORD[mood]
    have = set(words(reply))
    for n in required:
        if n not in have:
            reply += " " + n
            have.add(n)

    if companion_lines:
        prev = [w.lower() for w in words(companion_lines[-1])]
        if [w.lower() for w in words(reply)] == prev:
            reply += " again"

    msg_names = []
    for n in names(message):
        if n not in msg_names:
            msg_names.append(n)
    remember = []
    cur = ""
    for n in msg_names:
        cand = (cur + " " + n).strip()
        if len(cand) <= 100:
            cur = cand
        else:
            if cur:
                remember.append(cur)
            cur = n
    if cur:
        remember.append(cur)
    remember = remember[:10]

    return {"reply": reply, "remember": remember}


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for fn in sorted(os.listdir(in_dir)):
        if not fn.endswith(".in"):
            continue
        with open(os.path.join(in_dir, fn), encoding="utf-8") as f:
            case = json.loads(f.read())
        answer = solve(case)
        out_path = os.path.join(out_dir, fn[:-3] + ".out")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(answer, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
