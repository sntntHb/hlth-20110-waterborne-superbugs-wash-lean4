import random
from fractions import Fraction
rng = random.Random(20110)
for _ in range(5000):
    s1 = Fraction(rng.randint(1, 50), 100); s2 = Fraction(rng.randint(1, 50), 100)
    assert s1 * s2 < s1 and s1 * s2 < s2
    g = Fraction(rng.randint(100, 10000), 1); t1 = Fraction(rng.randint(1, 10), 1); t0 = t1 + Fraction(rng.randint(1, 14), 1)
    assert g * (t0 - t1) > 0
assert Fraction(1, 100) * Fraction(1, 100) == Fraction(1, 10000) < Fraction(1, 100)
print("HLTH-20110 VERIFY_ALL_PASS (5000 trials)")
