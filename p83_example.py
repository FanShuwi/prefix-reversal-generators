"""Direct finite proof for k=4, n=83, independent of the general criterion.

Find a conjugate of r_4 meeting the support of r_4 in exactly one point.
The commutator of these two double transpositions is a single 3-cycle.
Enumerate the orbit of its unordered support. If this orbit contains every
three-element set, the group contains a 3-cycle on each such set, together
with its inverse. These generate A_83. The full reversal r_83 is odd.
"""
from collections import deque
from math import comb

def reversal(n, length):
    return tuple(length - 1 - i if i < length else i for i in range(n))

def image(subset, permutation):
    return tuple(sorted(permutation[i] for i in subset))

def example(middle):
    n = 83
    generators = {j: reversal(n, j) for j in (4, middle, n)}
    first = (0, 1, 2, 3)
    queue = deque([(first, ())])
    seen = {first}
    while queue:
        support, word = queue.popleft()
        if len(set(support).intersection(first)) == 1:
            break
        for j, permutation in generators.items():
            target = image(support, permutation)
            if target not in seen:
                seen.add(target)
                queue.append((target, word + (j,)))
    else:
        raise ValueError("no suitable conjugate")

    def act(point, indices):
        for index in indices:
            point = generators[index][point]
        return point

    # List operations in time order. The conjugate is w r_4 w^{-1}.
    conjugate = word[::-1] + (4,) + word
    commutator = ((4,) + conjugate) * 2
    triple = tuple(i for i in range(n) if act(i, commutator) != i)
    assert len(triple) == 3
    seen = {triple}
    queue = deque([triple])
    while queue:
        subset = queue.popleft()
        for permutation in generators.values():
            target = image(subset, permutation)
            if target not in seen:
                seen.add(target)
                queue.append(target)
    assert len(seen) == comb(n, 3)
    assert (n // 2) % 2 == 1
    print(f"m={middle}, conjugating flips (in time order) {word}, "
          f"3-cycle support (1-based) {tuple(i+1 for i in triple)}, "
          f"all {len(seen)} triple supports reached")

if __name__ == '__main__':
    for middle in range(78, 83):
        example(middle)
