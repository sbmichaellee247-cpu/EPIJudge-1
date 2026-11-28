from test_framework import generic_test


def reverse_bits(x: int) -> int:
    # TODO - you fill in here.
    print(PRECOMPUTED_REVERSE[x & 0xFFFF])
    return 0


if __name__ == '__main__':
    exit(
        generic_test.generic_test_main('reverse_bits.py', 'reverse_bits.tsv',
                                       reverse_bits))
