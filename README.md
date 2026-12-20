# Odd cycle sums

A dependency-free Python tool for recovering integer vertex values from adjacent sums on an odd cycle.

```py
>>> from odd_cycle_sums import odd_cycle_vertices
>>> odd_cycle_vertices((11, 5, -2))
(2, 9, -4)

```

For vertices (x_i) with prescribed edge sums (e_i=x_i+x_{i+1}), alternating the edge equations leaves (2x_0=e_0-e_1+e_2-⋯+e_{L-1}). The first value is integral exactly when this alternating sum is even. The remaining values follow by subtraction, and the alternating equation ensures closure. Time and extra result space are linear in the cycle length; values can be signed and arbitrarily large.

`five_cycle_rotation` also normalizes any proper three-label five-cycle: the singleton goes first and the other labels then alternate.

Run `python -m unittest -v` to verify exact round trips and exhaustively check all 243 five-letter words.
