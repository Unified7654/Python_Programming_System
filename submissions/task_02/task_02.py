import math

def complex_roots(z: complex, n: int) -> list[complex]:
    if type(n) != int:
        raise TypeError("n должен быть целым!")
    if n <= 0:
        raise ValueError("n должен быть положительным!")

    r = abs(z)
    phi = math.atan2(z.imag, z.real)

    if r == 0:
        return [0j] * n

    r_n = r ** (1 / n)

    roots = []
    for k in range(n):
        angle = (phi + 2 * math.pi * k) / n
        roots.append(complex(r_n * math.cos(angle), r_n * math.sin(angle)))
    return roots

roots = complex_roots(1 + 0j, 4)
assert len(roots) == 4
assert all(abs(root ** 4 - 1) < 1e-9 for root in roots)
assert complex_roots(0j, 3) == [0j, 0j, 0j]
