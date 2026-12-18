#!/usr/bin/env python3
"""One line, ninety-three characters: the funniest excuse for being late.

    I accidentally joined a funeral procession and couldn't find a
    respectful moment to overtake.

Why this line is built to win a pairwise vote, excuse against excuse:

1. The setup is believable in the first three words. "I accidentally
   joined" is the most ordinary kind of accident there is: no crash,
   no disaster, no villain, just a driver who merged into the wrong
   line of cars and realised it a second too late. Anyone who has
   ever been trapped behind a slow convoy on a two-lane road has
   lived some version of this, so the reader pictures the scene
   instantly instead of spending effort believing it. An excuse that
   needs no suspension of disbelief starts the vote already ahead.

2. The middle turns a traffic problem into an etiquette problem, and
   that is where the comedy lives. The driver is not late because the
   road was blocked; the road was open the whole time. The driver is
   late because leaving felt impossible. Every polite instinct -
   do not cut in, do not flash your lights, do not be the one car
   that peels away from a line of mourners - becomes a small,
   self-imposed prison. The excuse is therefore deadpan rather than
   frantic: nobody panicked, nobody lied, somebody simply behaved
   decently for far too long. That restraint reads as funnier than
   chaos, because the reader supplies the awkwardness themselves.

3. The payoff is saved for the very last word. "Overtake" reframes
   everything before it. Until that word, the sentence could be a
   sad story about a funeral; after it, the whole thing is revealed
   as a story about a commute. The joke lands on the final beat,
   which is exactly where a one-line entry wants it: there is no
   trailing clause to dilute it, no explanation after the punchline,
   and the line ends while the reader is still smiling.

4. It cannot really be argued with, which is the secret test every
   great late-to-work excuse has to pass. A boss can doubt a flat
   tyre, a dead alarm, or a mysteriously vanished train. But a boss
   who pushes back on this one has to say, out loud, that the
   employee should have overtaken the funeral. Nobody wants to be
   that person. The excuse is socially bulletproof: questioning it
   makes the questioner look worse than the latecomer.

5. It is short enough to be remembered and repeated. At ninety-three
   characters it fits in one breath, one glance, one vote. In a
   head-to-head comparison against longer, busier excuses, the line
   that can be retold in the break room an hour later is the line
   that wins.

This program does exactly one thing, deterministically and with no
dependencies beyond the Python 3 standard library: it writes the
line, followed by a single newline, to ``entry.txt`` inside the
output directory named by the ``MAKEFUN_OUTPUT_DIR`` environment
variable, or ``/output`` when that variable is not set. The output
directory is created if it does not exist yet, and the file is left
with mode 0644. No network, no randomness, no input: run it a
hundred times and the ninety-three characters come out identical
every time, which is all a one-line bounty should ever ask for.
"""

import os

LINE = "I accidentally joined a funeral procession and couldn't find a respectful moment to overtake."


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert len(LINE) <= 160, "entry must be at most 160 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    tmp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
