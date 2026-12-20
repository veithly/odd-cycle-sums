import itertools
import random
import unittest

from odd_cycle_sums import five_cycle_rotation, odd_cycle_vertices


class OddCycleTests(unittest.TestCase):
    def test_signed_example(self):
        self.assertEqual(odd_cycle_vertices((11, 5, -2)), (2, 9, -4))

    def test_round_trip_many_odd_lengths(self):
        rng = random.Random(9083)
        for length in range(3, 42, 2):
            for _ in range(100):
                values = tuple(rng.randint(-10**30, 10**30) for _ in range(length))
                sums = tuple(values[i] + values[(i + 1) % length] for i in range(length))
                self.assertEqual(odd_cycle_vertices(sums), values)

    def test_integer_and_length_errors(self):
        for sums in ((), (2,), (1, 1, 1), (1, 3, 5, 7), (1, 1, 1, 1, 1)):
            with self.assertRaises(ValueError):
                odd_cycle_vertices(sums)
        for sums in ((1, 2, 3.0), (1, 2, True), (1, 2, '3')):
            with self.assertRaises(TypeError):
                odd_cycle_vertices(sums)

    def test_exhaustive_five_words(self):
        found = 0
        for labels in itertools.product(range(3), repeat=5):
            if len(set(labels)) != 3 or any(a == b for a, b in zip(labels, labels[1:] + labels[:1])):
                with self.assertRaises(ValueError):
                    five_cycle_rotation(labels)
                continue
            start = five_cycle_rotation(labels)
            word = labels[start:] + labels[:start]
            s, t, u, v, w = word
            self.assertEqual(len({s, t, u}), 3)
            self.assertEqual((t, u), (v, w))
            found += 1
        self.assertEqual(found, 30)

    def test_formula_and_rotation_for_three_distinct_weights(self):
        for s, t, u in itertools.permutations((-22, 50, 14)):
            sums = (s, t, u, t, u)
            for j in range(5):
                rotated = sums[j:] + sums[:j]
                i = five_cycle_rotation(rotated)
                self.assertEqual(rotated[i], s)
                mid = s // 2
                vertices = (mid+u-t, mid+t-u, u-mid, mid, t-mid)
                self.assertEqual(odd_cycle_vertices(rotated), vertices[j:] + vertices[:j])


if __name__ == "__main__":
    unittest.main()
