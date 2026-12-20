"""Run-length encoder: aaabbc -> a3b2c1.  Reads <id>.in from
$MAKEFUN_INPUT_DIR (default /input), writes <id>.out to
$MAKEFUN_OUTPUT_DIR (default /output).

No per-letter Python loop: byte i of x ^ (x >> 8), for the input as a
little-endian integer x, is data[i] ^ data[i+1] -- zero exactly where
a run continues.  Interleaving the data with that 0/1 run-end mask and
splitting on the mask gives one piece per run (b"a", b"a\\0a", ...),
which a C-level map() through a dict turns into tokens ("a1", "a2").
Nearly-all-singleton inputs instead expand to "a1b1c1..." by strided
slice assignment and fix the few longer runs with one regex
substitution (see _expand_and_fix); all-singleton and single-run
inputs are answered directly after exact verification.
"""

from os import environ, listdir

# Byte translation table: 0 -> 0, anything else -> 1.
_TO_01 = b"\x00" + b"\x01" * 255


class _PairDict(dict):
    """Maps an interleaved run piece to its output token."""

    def __missing__(self, piece):
        token = piece[-1:] + str((len(piece) + 1) // 2).encode()
        self[piece] = token
        return token


class _DigDict(dict):
    """Maps a run length to its decimal bytes."""

    def __missing__(self, length):
        token = str(length).encode()
        self[length] = token
        return token


def _expand(data):
    """data with a b"1" after every letter: b"ab" -> bytearray(b"a1b1")."""
    out = bytearray(2 * len(data))
    out[0::2] = data
    out[1::2] = b"1" * len(data)
    return out


def _expand_and_fix(data):
    """Expansion plus regex fix-up of runs longer than one letter.

    Returns None if the _sre pattern does not behave as expected, so
    the caller can use the main path instead.
    """
    try:
        import _sre

        # Opcodes for rb"(?P<c>.)1(?:(?P=c)1)+", as sre_compile emits
        # them; compiling via _sre avoids the cost of importing re.
        pattern = _sre.compile(
            rb"(?P<c>.)1(?:(?P=c)1)+",
            0,
            [14, 4, 0, 4, 4294967295, 17, 0, 2, 17, 1, 16, 49, 23, 7, 1,
             4294967295, 11, 0, 16, 49, 18, 1],
            1,
            {"c": 1},
            (None, "c"),
        )
        digits = _DigDict({i: str(i).encode() for i in range(2, 100)})

        def repl(match):
            return match[1] + digits[len(match[0]) >> 1]

        if pattern.sub(repl, b"a1a1a1b1c1c1") != b"a3b1c2":
            return None
        return pattern.sub(repl, _expand(data))
    except Exception:
        return None


def encode(data):
    n = len(data)
    if n == 0:
        return b""
    x = int.from_bytes(data, "little")
    # Byte i is data[i] ^ data[i+1] (last byte is data[-1] itself):
    # zero exactly where the same letter continues.
    diff = (x ^ (x >> 8)).to_bytes(n, "little")

    sample = n if n < 8192 else 8192
    equal = diff.count(b"\x00", 0, sample - 1) if sample > 1 else 0
    if equal == 0:
        # Possibly every run has length 1; verify over the whole line.
        if b"\x00" not in diff:
            return _expand(data)
    elif equal == sample - 1:
        # Possibly one single run; verify exactly.
        if data == data[:1] * n:
            return data[:1] + str(n).encode()
    elif n >= 32768 and equal * 16 < sample:
        # Few equal neighbours: expansion plus regex fix-up wins.
        fixed = _expand_and_fix(data)
        if fixed is not None:
            return fixed

    # Main path: interleave data with the run-end mask, split into
    # run pieces, map each piece to its token, join.
    mask = diff.translate(_TO_01)
    buf = bytearray(2 * n)
    buf[0::2] = data
    buf[1::2] = mask
    pieces = bytes(buf).split(b"\x01")

    pair = _PairDict({b"": b""})  # trailing piece after the last mask byte
    for code in range(97, 123):
        ch = bytes((code,))
        pair[ch] = ch + b"1"
        piece = ch + b"\x00" + ch
        pair[piece] = ch + b"2"
        piece += b"\x00" + ch
        pair[piece] = ch + b"3"
        piece += b"\x00" + ch
        pair[piece] = ch + b"4"
    return b"".join(map(pair.__getitem__, pieces))


def main():
    indir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(indir)[0]
    with open(indir + "/" + name, "rb") as f:
        data = f.read().rstrip(b"\r\n")
    stem = name[:-3] if name.endswith(".in") else name
    with open(outdir + "/" + stem + ".out", "wb") as f:
        f.write(encode(data))


main()
