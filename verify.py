"""Finite certificates for Proof.md. Run with Python 3.8+ without -O."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import isqrt


if not __debug__:
    raise SystemExit("Assertions must be enabled.")

sites = range(7)
lines = [tuple((start + offset) % 7 for offset in (0, 1, 3)) for start in sites]
edges = list(combinations(sites, 2))
half = Fraction(1, 2)


def incidence():
    assert len(set(map(frozenset, lines))) == 7
    assert Counter(tuple(sorted(pair)) for line in lines for pair in combinations(line, 2)) == Counter(edges)
    assert sorted((left - right) % 7 for left, right in permutations(lines[0], 2)) == list(range(1, 7))
    rate = 3 - Fraction(1, 3)
    source = 2 * len(lines) * rate
    target = len(edges) * 2
    assert source / 8 == Fraction(target, 9) > 0
    assert source / target == Fraction(8, 9) == 2 / (6 / rate)
    print('7 lines, 21 unique pairs; finite bound 9m <= 8n')


def supports(groups, coefficients, degree):
    assert sum(coefficients) == 0
    for group in groups:
        assert len(set(group)) == len(coefficients) >= 2
    for site in sites:
        incident = [index for index, group in enumerate(groups) if site in group]
        assert len(incident) == degree
        assert all(set(groups[index]) - {site} for index in incident)
        digits = [4**index * coefficients[groups[index].index(site)] for index in incident]
        strings = list(product((0, 1), repeat=degree))
        weights = {sum(bit * digit for bit, digit in zip(bits, digits)) for bits in strings}
        assert len(weights) == len(strings) == 2**degree
        completions = 2 ** (len(groups) - degree)
        assert Fraction(completions, 2 ** len(groups)) == Fraction(1, 2**degree)
    return degree


def crossing(groups, colors):
    return sum(len({colors[site] for site in group}) > 1 for group in groups)


def cuts():
    source = supports(lines, (1, 1, -2), 3)
    target = supports(edges, (1, -1), 6)
    assert Fraction(2 * source, target) == 1
    for colors in product(range(2), repeat=7):
        size = sum(colors)
        assert 2 * crossing(lines, colors) == crossing(edges, colors) == size * (7 - size)
    print('Free and tight supports; uniform singleton logs 3, 6; all 128 cuts verified')


def ratio_interval(sizes, rainbow):
    scale = 10**6
    widths = [size * (7 - size) for size in sizes]
    floors = [isqrt(width * scale**2) for width in widths]
    lower = Fraction(sum(floors), scale)
    upper = lower + Fraction(len(sizes), scale)
    return 1 - 2 * rainbow / lower**2, 1 - 2 * rainbow / upper**2


def mergings():
    maxima = Counter()
    count = 0
    for colors in product(range(3), repeat=7):
        count += 1
        sizes = tuple(sorted(Counter(colors).values()))
        if len(sizes) < 3:
            assert 2 * crossing(lines, colors) == crossing(edges, colors)
            continue
        rainbow = sum(len({colors[site] for site in line}) == 3 for line in lines)
        assert crossing(edges, colors) == 2 * crossing(lines, colors) + rainbow
        maxima[sizes] = max(maxima[sizes], rainbow)
    assert count == 2187
    assert maxima == {(1, 1, 5): 1, (1, 2, 4): 2, (1, 3, 3): 3, (2, 2, 3): 4}
    winner = (2, 2, 3)
    assert [size * (7 - size) for size in winner] == [10, 10, 12]
    lower, upper = ratio_interval(winner, maxima[winner])
    assert lower > Fraction(8, 9)
    assert all(upper < ratio_interval(sizes, maxima[sizes])[0] for sizes in maxima if sizes != winner)
    print('2187 colorings; minimum 1 - 8/(sqrt(12) + 2 sqrt(10))^2')


def distance(first, second, valuation, branch):
    assert branch in (first, second, valuation)
    assert branch <= min(first, second, valuation)
    return first + second - 2 * branch


def generic_difference(center, fixed, exponent):
    """Lowest exponent in (center - fixed) + t^exponent u, with u fresh."""
    terms = [exponent]
    if center != fixed:
        terms.append(0)
    return min(terms)


def disk_geometry():
    rows = [tuple(1 if site in (arm, 3) else -1 for site in range(4)) for arm in range(3)]
    rows += [(1, 1, 1, 1), (0, 0, 0, -4)]
    assert all(sum(column) == 0 for column in zip(*rows))
    for centers in permutations(range(4), 3):
        spare, = set(range(4)) - set(centers)
        for arm, center in enumerate((*centers, spare)):
            for short, movement in ((1, 0), (0, 1)):
                length = short + movement
                depths = [half * (length + slope * movement) for slope in rows[arm]]
                for left, right in combinations(range(4), 2):
                    valuation = generic_difference(center, centers[left], movement) if right == 3 else 0
                    assert valuation == (movement if (left, right) == (arm, 3) else 0)
                    actual = distance(depths[left], depths[right], valuation, valuation)
                    if arm == 3:
                        assert actual == length + movement
                    else:
                        same_pair = rows[arm][left] == rows[arm][right]
                        assert actual == (short if same_pair else length)
    for depth, extra, gap in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        movement = depth + extra
        initial = movement + gap
        fourth = initial - 2 * movement
        valuation = generic_difference(0, 0, -movement)
        assert all(generic_difference(0, fixed, -movement) == -movement for fixed in range(4))
        assert distance(0, fourth, valuation, valuation) == initial
        assert distance(-depth, fourth, valuation, valuation) == initial - depth
        assert distance(initial, fourth, valuation, valuation) == 2 * initial
        assert distance(-depth, -depth, -depth, -depth) == 0
        assert distance(depth, -depth, -depth, -depth) == 2 * depth
        assert distance(depth, extra, 0, 0) == depth + extra
    print('Five harmonic rows, all center roles, collision and outer cone identities')


def decoder():
    star_constant = 3
    star_slope = -3 + (2 - 2) + (2 * Fraction(3, 2) - 2)
    assert -Fraction(star_constant, star_slope) == Fraction(3, 2)
    inner = Fraction(1, 4)
    assert 2 * half == 1 and half + inner == Fraction(3, 4) <= 1
    triple_lower = half - 1 / (2 / half)
    assert triple_lower == inner
    collision_slope = 2 * (half - inner) - triple_lower
    assert collision_slope == inner and 1 + 2 * collision_slope == Fraction(3, 2)
    assert 2 / half == 4
    correction_denominator = (1, 2)
    contact_offset = 1 + 2 * collision_slope
    constant = (2 - contact_offset) * correction_denominator[0]
    linear = (2 - contact_offset) * correction_denominator[1] - 1
    assert (constant, linear) == (half, 0)
    assert tuple(term / constant for term in correction_denominator) == (2, 4)
    print('Star bound 3/2, decoder slope 1/4, contact correction 1/(4b+2)')


if __name__ == '__main__':
    incidence()
    cuts()
    mergings()
    disk_geometry()
    decoder()
