"""Invent a word we need, for make.fun.

The brief: coin one new English word and define it in a single clear line,
at most 140 characters. The word must fill a real gap, land in one reading,
and be sayable, spellable and memorable. Tabnesia (tab + amnesia) names the
moment everyone knows: a new tab opens, and the reason for opening it is
already gone. Short, pronounceable, and the definition is the experience.
"""

LINE = "tabnesia (n.): opening a new browser tab and instantly forgetting why you opened it."

# The entry must be exactly one line of 1-140 characters: a new word and
# its definition. The sealed scorer rejects whitespace-only text, so fail
# loudly instead of writing it.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, limit is 140"
assert "\n" not in LINE, "entry must be a single line"
assert LINE.strip(), "entry must not be only whitespace"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
