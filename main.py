#!/usr/bin/env python3
"""Sum the squares of the even integers in the single input file.

The input is one line of space-separated integers (up to 500,000 of
them, each up to 1,000 digits, negatives allowed).  Only even values
contribute; the exact total is written as decimal text plus a newline.
"""

import os
import sys


def main() -> None:
    # Squares of 1,000-digit values stay well under the default
    # int<->str digit cap, but lift it anyway so nothing can trip it.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)

    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    if len(names) != 1:
        raise SystemExit(f"expected exactly one .in file, found {len(names)}")
    name = names[0]

    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()

    total = 0
    to_int = int
    for token in data.split():
        # Parity is decided by the final digit alone, so odd values --
        # however many digits they carry -- never pay for a big-int
        # conversion we would only throw away.  Digit bytes run
        # b'0'..b'9' = 48..57, so an even final byte means an even
        # final digit, sign included: -4 ends in b'4' just like 4.
        if not token[-1] & 1:
            value = to_int(token)
            total += value * value

    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join("/output", out_name), "wb") as fh:
        fh.write(str(total).encode("ascii"))
        fh.write(b"\n")


if __name__ == "__main__":
    main()
