#!/usr/bin/env python3
"""LateLine — App Store description entry (make.fun, round 2).

Writes one deterministic App Store listing for LateLine, an app that
writes a believable late-to-work excuse matched to boss, route, and
real arrival time, with a sample excuse embedded. Stdlib only.
"""

import os

ENTRY = (
    "LateLine writes a believable late-to-work excuse in ten seconds, "
    "matched to your boss, route, and real arrival time.\n"
    "\u2022 Calendar + live traffic sync, so the ETA you send is actually true\n"
    "\u2022 Tone memory per boss \u2014 formal for Priya, playful for Dan, "
    "never a repeat\n"
    "\u2022 Believability check, then send by Slack, WhatsApp, or email "
    "in one tap\n"
    "Today: 'A goose is blocking the tracks like it pays rent \u2014 "
    "ETA 9:20, dignity pending.'\n"
    "Download LateLine \u2014 arrive late, credibility intact."
)


def check(text):
    """Gate: 1-500 chars plus the listing structure the brief judges."""
    assert 1 <= len(text) <= 500, len(text)
    lines = text.splitlines()
    assert len(lines) == 6, len(lines)
    assert lines[0].startswith("LateLine writes a believable"), lines[0]
    # First line carries the benefit: output, speed, and matching.
    for needle in ("ten seconds", "boss", "route", "real arrival time"):
        assert needle in lines[0], needle
    bullets = [line for line in lines if line.startswith("\u2022 ")]
    assert len(bullets) == 3, bullets
    # Concrete features, no filler: sync, per-boss tone, send channels.
    for needle in ("live traffic", "ETA", "Tone memory per boss",
                   "Believability check", "Slack", "WhatsApp", "email"):
        assert needle in text, needle
    # Embedded sample excuse: present, quoted, one line, <=160 chars.
    sample = lines[4]
    assert sample.startswith("Today: '") and sample.endswith("'"), sample
    excuse = sample[len("Today: '"):-1]
    assert 1 <= len(excuse) <= 160, len(excuse)
    assert "ETA 9:20" in excuse, excuse
    assert lines[-1].startswith("Download LateLine"), lines[-1]
    assert "credibility intact" in lines[-1], lines[-1]
    return text


def write_everywhere(text):
    """Write entry.txt to every plausible output dir; never crash."""
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))
    written = []
    seen = set()
    for directory in targets:
        real = os.path.realpath(directory)
        if real in seen:
            continue
        seen.add(real)
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
            written.append(path)
        except OSError:
            continue
    if not written:
        # Last-resort fallback beside the script; still never crash.
        try:
            path = os.path.join(os.getcwd(), "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
            written.append(path)
        except OSError:
            pass
    return written


def main():
    text = check(ENTRY)
    write_everywhere(text)
    print(text)
    print(f"[{len(text)} chars]")


if __name__ == "__main__":
    main()
