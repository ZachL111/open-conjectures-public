"""Optional all-integer replay of the K=16 terminal rows from check.py."""
from io import StringIO

import check

if not __debug__:
    raise RuntimeError("Enable assertions for verification.")


def replay():
    check.K = 16
    data = StringIO()
    check.ordinary(data)
    data.seek(0)
    rows = total = 0
    for line in data:
        m, sigma, last, length, *targets = map(int, line.split())
        assert length == len(targets) > 0
        d = 2*m-sigma
        rows += 1
        candidates = range(max(last, sigma//d)+1, 4*m//d+1)
        total += len(candidates)
        for p in candidates:
            divisor = d*p-sigma
            product = sigma*(p+1)
            for excess in targets:
                assert (product-excess) % divisor != 0
    assert (rows, total) == (53447, 377298248)
    print("Rows", rows, "all integer candidates", total, "hits 0")


if __name__ == "__main__":
    replay()
