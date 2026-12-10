# four-words-one-room: one-line entry for "Four Words, One Room: The Line You Said Out Loud".
# Writes the entry text to /output/entry.txt (and prints it).
# Gate: entry.txt must be UTF-8 text of 1 to 140 characters, not only white space.
# The entry: one sentence of context, then the quoted line.
# Why this line wins: the room is the job interview (who was there, what just
# happened, what the speaker wanted — the job); the regret unfolds INSIDE the
# quoted line itself ("— oh. Oh no.") instead of being explained by the context;
# and it sounds said, not written — a bold claim collapsing mid-sentence into a
# horrified realisation. No real names, no company names, nothing identifying.
import os

LINE = 'In the interview, they asked why I left. "My old boss was an idiot — oh. Oh no. You\'re friends, aren\'t you?"'

# Fail loudly rather than hand the grader an invalid entry: the gate is 1-140 chars.
assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters, gate is 1-140"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
