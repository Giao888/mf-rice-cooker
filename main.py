"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Years on the counter, silent. The cooker's confession is one line:
not a one-trick pot at all, but a steamer, a stewer, a baker, and
the keeper of warm dinners. Running this program finally says it,
into entry.txt in the harness output folder.
"""

import os

CONFESSION = (
    "I've waited years to say this: I'm no one-trick pot "
    "\u2014 I steam, I stew, I bake, and keep dinner warm "
    "while you decide what to order instead."
)

CAP = 140
OUT_NAME = "entry.txt"


def confession():
    """Return the cooker's line, measured against the 140 gate.

    It watched every takeaway menu you ever ordered from; the
    least the gate can do is let it finish its sentence.
    """
    if not 1 <= len(CONFESSION) <= CAP:
        raise ValueError("confession must fit the 140-character gate")
    return CONFESSION


def say_it(folder):
    """Write the confession to entry.txt in folder, no newline added."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, OUT_NAME)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(confession())


def main():
    # MAKEFUN_OUTPUT_DIR is set by the harness; /output is only the
    # fallback for running this file by hand.
    say_it(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
