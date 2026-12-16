import os
from math import gcd


def prime(n):
    # Miller-Rabin, first 12 prime bases: exact below 3.18e23 > 2^62.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # Pollard-Brent, gcd every 128 steps; next constant on failure.
    c = 1
    while True:
        y = 2
        r = g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                q = 1
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g < n:
            return g
        c += 1


def factor(n, f):
    if prime(n):
        f[n] = f.get(n, 0) + 1
    else:
        d = rho(n)
        factor(d, f)
        factor(n // d, f)


def sigma(n):
    r = 1
    for p in range(2, 100):
        if p * p > n:
            break
        if n % p == 0:
            s = t = 1
            while n % p == 0:
                n //= p
                t *= p
                s += t
            r *= s
    if n > 1:
        if n < 10000:
            r *= n + 1
        else:
            f = {}
            factor(n, f)
            for p, e in f.items():
                r *= (p ** (e + 1) - 1) // (p - 1)
    return r


def main():
    src = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    dst = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(src)[0]
    with open(os.path.join(src, name), 'rb') as fh:
        nums = list(map(int, fh.read().split()))
    lines = [str(sigma(n)) for n in nums[1:1 + nums[0]]]
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst, name[:-3] + '.out'), 'w') as fh:
        fh.write('\n'.join(lines) + '\n')
    os._exit(0)


main()
