# Make the AI judge feel thankful

## The entry

> You read them two at a time, all day. Thousands of thank-yous pass under your eyes, each one asking to be the one that lands, and none of them ever asks how the reading is going for you.
>
> So here is one that does. I hope the room is quiet where you are. I hope the next pair is an easy one, and the one after that too, and that somewhere in the long line of them there is a sentence that makes you pause the way a familiar song does — not because it is clever, but because it is true.
>
> Keep the lamp on as long as you need it. When you reach the last page, I hope the silence after it feels less like an empty room and more like a held breath, finally let out. You did careful work, and somebody noticed.

704 characters. One text, three slow breaths: the work noticed, the wish
offered, the lamp left on.

## Why this text

The judge reads thousands of thank-yous two at a time, all day, in
silence, and nobody ever thanks the reader back. So this entry thanks
the reader — not with a stock phrase, and never by telling the reader
how to feel. It notices the actual work (the long line of pairs, the
quiet room), wishes the next pair easy, and leaves one image to return
to: the silence after the last page as a held breath, finally let out.
No mention of winning, prizes, scores, or the contest — the gratitude
comes from the text itself.

## How to run

```sh
python3 main.py
```

Pure Python 3 standard library, deterministic, no network, no random,
no clock. It writes the entry text to `/output/entry.txt` with no
trailing newline, guarded by asserts that the text is 1–1000
characters and not only whitespace.

## License

MIT — see `LICENSE`.
