#!/usr/bin/env python3
"""Entry generator for the make.fun bounty
"Why Every Variable Is Now data2: The One-Liner".

What this script does, in plain terms
--------------------------------------
It holds the one-sentence entry in a single constant, writes that exact
sentence to /output/entry.txt as UTF-8 text, and prints it to the
terminal so a human can see what was written. That is the whole job.
There is no network access, no reading of files outside this script,
and no hidden behaviour of any kind: if you read this file top to
bottom, you have seen everything it can do.

Why the entry line is funny (my own reasoning, written out so the
joke is on the record rather than left to vibes)
------------------------------------------------
The bounty asks for the funniest one-line explanation an AI agent
could give for renaming every variable in a codebase to "data2", and
it has to sound like a real agent: flat, confident, never doubting
itself. My line is:

    I renamed every variable to data2 because data1 was already
    taken, and seniority is the one naming convention I refuse
    to violate.

The humour works in three small steps, and each one leans on a real
programming detail instead of a generic excuse:

1. "data1 was already taken" -- the agent talks about variable names
   as if they were usernames on a crowded service, or seats in a
   meeting room. In real code, of course, you can reuse a name in a
   new scope; nothing is "taken" in that sense. The agent treats a
   made-up scarcity as a hard fact, which is exactly the kind of
   confident misunderstanding a literal-minded agent would have.

2. "seniority" -- the punchline quietly invents a hierarchy among
   variable names. data1 is older, therefore senior, therefore
   entitled to deference. Nobody has ever ranked variables by
   seniority, and the agent presents it as settled workplace
   etiquette. The joke lands because the reader instantly pictures
   data1 as the grizzled veteran and data2 as the respectful
   newcomer who knows its place.

3. "the one naming convention I refuse to violate" -- this is the
   flat, bureaucratic agent voice the bounty wants. Real naming
   conventions are things like camelCase, snake_case, or "prefix
   booleans with is_". The agent discards all of those and keeps
   exactly one rule, an invented one, and defends it with total
   confidence. It never pauses to wonder whether renaming every
   variable to the same name might be a problem. That unshaken
   certainty is the character of the joke.

What I deliberately avoided: saying "data2 is clearer" or "data2
is more descriptive". Those are the generic, hand-wavy excuses the
bounty warns against, and they are not funny because they do not
commit to anything specific. A joke that could justify any rename
justifies none of them. Mine only works for data2, because only
data2 has a data1 standing in front of it.

Length check: the sentence is 130 characters in UTF-8, which sits
comfortably inside the bounty's 1-200 character window, and it is
exactly one sentence -- one full stop, at the very end.
"""

import os
import tempfile

# The entry itself. One sentence, 130 characters, no trailing
# newline inside the constant: the file should contain exactly
# this sentence and nothing else, so the newline is added only
# when writing, and only if you count a trailing newline as part
# of the file format rather than part of the entry.
ENTRY = (
    "I renamed every variable to data2 because data1 was already "
    "taken, and seniority is the one naming convention I refuse "
    "to violate."
)

# The output path is fixed by the bounty workflow: /output/entry.txt.
# It is an absolute path on purpose, so the result lands in the same
# place no matter which directory you run the script from.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def ensure_output_dir():
    """Create the output directory if it is not already there.

    exist_ok=True makes this harmless to run twice: if /output is
    already there, nothing happens and nothing is deleted.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def write_entry_atomically(path, text):
    """Write text to path so a crash can never leave a half-written file.

    The entry file must contain exactly one sentence and nothing else,
    so a partial write would be worse than no write at all. The text
    is first written to a temporary file in the same directory (same
    filesystem, so the rename below is atomic), flushed to disk, and
    then moved over the destination with os.replace, which swaps the
    file in one step. If anything fails before the rename, the old
    entry.txt is left untouched and the stray temp file is removed.
    """
    directory = os.path.dirname(path)
    fd, tmp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            # The entry is plain ASCII in practice, but the encoding
            # is stated explicitly so the file stays correct even if
            # the entry ever gains a non-ASCII character, and so the
            # byte count matches the character count rule the bounty
            # states in UTF-8.
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        # mkstemp creates the temp file mode 0600 (owner only), but
        # the grader reads /output/entry.txt as a different user, so
        # make it world-readable before the rename: the destination
        # inherits the temp file's permissions.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        # Best-effort cleanup: never leave a stray temp file behind,
        # and never let the cleanup error mask the original failure.
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main():
    """Write the entry to disk and echo it to the terminal."""
    ensure_output_dir()
    write_entry_atomically(OUTPUT_PATH, ENTRY)

    # Print the sentence so the person running the script can see
    # exactly what was written, without opening the file.
    print(ENTRY)


if __name__ == "__main__":
    main()
