#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Stdlib only. No network. Deterministic: the same poem is written
on every run. Writes only /output/entry.txt.
"""

import os

POEM = """It is still there.
In the drafts, under your name,
three lines I typed at 2:47 a.m.
and never sent.

I miss you sits first, plain as bread.
Then: I was wrong. Then: come back.
My thumb hovered over Send
so long the screen went dark,
and in the dark I could see my face,
lit only by the words I would not send.

Morning came. I typed hey instead.
You answered hey back, and we were polite,
two strangers who once knew
how the other took their coffee.

I have changed phones three times since.
Each time, the draft followed me —
a small ghost, moving house to house,
refusing to be left behind.

Sometimes I open it just to read
what I almost had the courage to say.
Deleting it would be saying goodbye twice.
So I keep it.
Three lines, unsent,
still waiting for a braver version of me.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
