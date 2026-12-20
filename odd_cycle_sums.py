"""Recover integer vertices from adjacent sums on an odd cycle."""

from collections.abc import Sequence


def odd_cycle_vertices(edge_sums: Sequence[int]) -> tuple[int, ...]:
    """Return the unique integer vertex vector, or raise ValueError.

    Edge i joins vertices i and (i + 1) mod len(edge_sums).
    Inputs are ordinary signed integers. The cycle needs odd length >= 3.
    """
    length = len(edge_sums)
    if length < 3 or length % 2 == 0:
        raise ValueError("expected an odd length of at least three")
    if any(type(value) is not int for value in edge_sums):
        raise TypeError("edge sums must be integers")
    alternate = sum(value if i % 2 == 0 else -value
                    for i, value in enumerate(edge_sums))
    if alternate % 2:
        raise ValueError("no integer vertex vector")
    vertices = [alternate // 2]
    for value in edge_sums[:-1]:
        vertices.append(value - vertices[-1])
    return tuple(vertices)


def five_cycle_rotation(edges: Sequence[int]) -> int:
    """Return the rotation starting at the singleton of a proper 3-label word.

    A valid input has length five, exactly three hashable labels,
    and every pair of cyclically adjacent labels differs. The rotated word
    then has the form (s, t, u, t, u).
    """
    if len(edges) != 5:
        raise ValueError("expected a five-cycle")
    if len(set(edges)) != 3:
        raise ValueError("expected three distinct labels")
    if any(edges[i] == edges[(i + 1) % 5] for i in range(5)):
        raise ValueError("adjacent labels must differ")
    index, = (i for i, value in enumerate(edges) if edges.count(value) == 1)
    return index
