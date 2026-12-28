"""Use explicit reverse splits to check an upper bound on legal mergers."""
from fractions import Fraction
from itertools import combinations

from check_inverse import distances, recoveries


def check(n):
    links = list(combinations(range(n), 2))
    largest = Fraction(0)
    count = total = 0
    witness = None
    for m in range(n-1, len(links)+1):
        for chosen in combinations(links, m):
            edges = set(chosen)
            if distances(range(n), edges) is None:
                continue
            total += 1
            allowed = sum(recoveries(edges, a, b)+recoveries(edges, b, a)
                          for a, b in chosen)
            r = Fraction(allowed, 2*m)
            if n >= 3 and r > Fraction(2, 3):
                raise AssertionError(chosen)
            if r > largest:
                largest, count, witness = r, 0, chosen
            count += r == largest
    print(n, total, largest, count, witness)


if __name__ == "__main__":
    print("n connected max_fraction number_at_max example")
    for n in range(2, 7):
        check(n)
