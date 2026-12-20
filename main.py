import os

# Even-square sum: read the single test line from the input directory
# (MAKEFUN_INPUT_DIR, else /input) and write the sum of the squares of
# its even integers to the output directory (MAKEFUN_OUTPUT_DIR, else
# /output) as <id>.out. Standard input is closed by the grader and
# standard output is not read, so file I/O is the only correct route.
#
# Parity comes from the last byte of each token: ASCII '0' is 48 (even),
# so a byte's parity is its digit's parity, including for negative
# numbers. Only even integers are converted with int(), so odd integers
# — even 1,000-digit ones — cost nothing. Python's exact integers handle
# the up-to-1,000-digit inputs; the answer has at most 2,006 digits.


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    total = 0
    for tok in data.split():
        # Last byte is the final digit; ASCII '0' is 48 (even), so the
        # byte's parity is the digit's parity. Only even integers are
        # converted to int at all, which skips all odd (incl. huge) ones.
        if (tok[-1] & 1) == 0:
            n = int(tok)
            total += n * n
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(str(total))
        f.write("\n")


main()
