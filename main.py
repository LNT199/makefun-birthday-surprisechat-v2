"""A tiny script for one very badly timed birthday greeting.

The joke rests on a familiar kind of guilt: the date was not
forgotten for weeks, it surfaced at the last possible minute.
That two-minute scramble turns a kind message into a leak,
because the nearest group thread happens to be the secret one
where friends are quietly arranging the celebration itself.
So the excuse and the confession arrive in the same breath.
"""

from pathlib import Path


# The single line this program exists to deliver. It is kept
# verbatim; everything around it is just plumbing that stores
# a copy for the checker and echoes it for a human reader.
ENTRY = "I didn't forget. I remembered at 11:58, panicked, and sent 'happy birthday!!' to the group chat planning your surprise party. Surprise."


def save_copy(text):
    """Best-effort write of the entry to the expected output file."""
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        # A read-only filesystem should not silence the entry.
        pass


def run():
    # Persist first, then print, so both audiences see the line
    # even if one of those two channels happens to be unavailable.
    save_copy(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    run()
