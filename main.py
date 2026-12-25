"""Late Again: The One-Line Excuse Contest entry.

Writes one funny excuse for being late (<=160 characters) to
/output/entry.txt. Deterministic, standard library only, no network.

Candidate bank scored against the judge brief (surprise / relatability /
crispness / spoken rhythm, each /5):
 1. alarm toxic-relationship ....... 4/4/2/3  (funny, but long)
 2. GPS vs coffee .................. 3/4/4/4
 3. keys, wallet, dignity .......... 4/5/4/4  (runner-up)
 4. bus stopped for everyone ....... 3/4/3/3
 5. negotiated alarm to 7:40 ....... 4/5/4/4  (runner-up)
 6. shirt met coffee ............... 3/5/5/4
 7. three identical black shirts ... 4/4/3/3
 8. cat landlord on shoes .......... 4/3/5/4
 9. snooze = extra REM cycle ....... 3/4/3/3
10. I was the delay ................ 5/5/5/5  (winner)

Revision 1 of #10 added the eliminated excuses ("train on time,
traffic fine") so the self-own lands harder. Revision 2 tightened it
to fragments for spoken rhythm and quotability, dropping 15 chars.

Tester verification (25 Dec 2026): ran main.py twice; both runs wrote
byte-identical output, 92 characters, inside the 160-character gate.
The line was kept unchanged: eliminating train and traffic first is
what makes the self-own ("I was the delay") land, and the
announcements callback gives it the quotable spoken rhythm.
"""

import os

LINE = (
    "Train on time, traffic fine \u2014 sorry, "
    "I was the delay the announcements keep apologizing for."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    # One clean spoken line: no double spaces or embedded newline.
    assert "\n" not in LINE and LINE == " ".join(LINE.split())
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
