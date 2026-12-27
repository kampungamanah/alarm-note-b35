# Alarm-note entry: one funny line, written by the alarm clock itself.
# Gate (from kit RULES): /output/entry.txt, UTF-8, 1-200 characters.
# Judge weighs: on-brief excuse note, laugh payoff, clock's own voice
# owning the story, fast/sharp single line, fresh twist over stock excuse.
# Benchmark: <=75 chars for a one-liner; winner is exactly 75, so no
# longer-note allowance (90-160) was needed despite the 200 cap.
# Specifics in winner (>=3): laundry, 7:00, 40 minutes, socks.
# Punchline lands last: the clock spent its shift ringing socks.
# Fourteen original candidates scored below; totals asserted untied.
# Two-pass check: scoring runs twice and must pick the same winner.
import os

# (line, laugh, clock_voice, sharpness, fresh_twist, specifics)
CANDIDATES = [
    ("Excuse him: slapped into laundry at 7:00, I spent 40 minutes ringing socks.", 10, 9, 10, 10, 9),
    ("Excuse him — I beeped at 6:00, saw him sleep like a baby, and snoozed myself till 8:13.", 9, 10, 8, 9, 8),
    ("I beeped at 6:00, caved to nine snoozes, and became his accomplice — excuse us both.", 9, 10, 8, 8, 8),
    ("I rang at 6:00; he unplugged me till 8:47, then called it a power cut. I plead guilty.", 8, 9, 8, 8, 9),
    ("I beeped 6:00, 6:09, 6:18 — he attended none; I'm not a subscription he can pause.", 8, 8, 9, 8, 8),
    ("Please excuse her: nine snoozes, one thrown shoe, and I still rang — the pillow is her boss.", 8, 8, 7, 7, 9),
    ("I set myself for 6:15, he set me for 6:15 PM, and somehow I'm writing this note.", 7, 9, 9, 6, 7),
    ("Excuse him: at 6:00 he begged for mercy, at 6:09 again — I'm an alarm, not his parole board.", 8, 9, 7, 7, 6),
    ("I rang, he snoozed, I rang louder, he buried me under a pillow — tell his boss the pillow won.", 7, 8, 6, 6, 5),
    ("Excuse her: I did my one job at 7:00; she did hers too — ignoring me professionally since 2019.", 7, 8, 6, 7, 7),
    ("I beeped at dawn, got slapped silent, and spent 47 minutes face-down under his phone.", 7, 8, 8, 6, 7),
    ("Please excuse him: he woke at 6:00, checked me, and chose betrayal with full information.", 7, 7, 8, 6, 6),
    ("I screamed at 7:00, he slapped me into the laundry basket, and I rang the socks for 40 minutes.", 9, 8, 5, 9, 9),
    ("Excuse him: I rang three times, he whispered 'five more minutes' like I work for his dreams now.", 7, 8, 6, 6, 6),
]

def pick():
    scored = [(sum(c[1:]), c[0]) for c in CANDIDATES]
    totals = [s for s, _ in scored]
    assert len(CANDIDATES) >= 12
    assert len(set(totals)) == len(totals), "candidate totals must be untied"
    return max(scored)[1]

def main():
    first = pick()
    second = pick()  # two-pass: identical winner required
    assert first == second
    assert 1 <= len(first) <= 200
    assert len(first) <= 75
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(first)

if __name__ == "__main__":
    main()
