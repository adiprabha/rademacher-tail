"""Auditor R4-G1a: bit conventions of zero.cpp `grouped` (ported literally) versus the group table of the text
(document l.110-115), for every m in 0..8, every peeled mask and every leader index.

    python3 -m src.r4G1a_groups
"""
from src.r4G1a_check import in_group


def bits(x):
    return bin(x).count("1")


def grouped_code(m, mask, b):
    """literal port of zero.cpp lines 53-60 (bit i of mask = 1 means r_{i+1} positive; b bit0 flips b, bit1 flips a)."""
    k = m - bits(mask) + bits(b)
    if m == 3:
        return k == 1 and b != 2
    if m == 4:
        return (k == 1 and (mask & 12) == 12) or (mask == 3 and b == 0)
    if m == 6:
        return k == 2
    if m == 8:
        return k == 3 and b < 2
    return False


def main():
    sizes = {}
    for m in range(9):
        cnt = 0
        for mask in range(1 << m):
            sr = tuple(1 if (mask >> i) & 1 else -1 for i in range(m))
            for b in range(4):
                sa = -1 if b & 2 else 1
                sb = -1 if b & 1 else 1
                g1 = grouped_code(m, mask, b)
                g2 = in_group(m, sa, sb, sr)
                assert g1 == g2, (m, mask, b)
                cnt += g1
        sizes[m] = cnt
    assert sizes == {0: 0, 1: 0, 2: 0, 3: 4, 4: 5, 5: 0, 6: 28, 7: 0, 8: 84}, sizes
    print("grouped() of zero.cpp == table membership for all m<=8, masks, leaders; group sizes", sizes)


if __name__ == "__main__":
    main()
