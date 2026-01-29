def gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a

def find_coprime(phi: int) -> int:
    e = 2
    while gcd(a=e, b=phi) != 1:
        e += 1
    return e

def mod_inverse(coprime: int, phi: int) -> int:
    for d in range(1, phi):
        if (d * coprime) % phi == 1:
            return d
    raise Exception("Modular inverse not found!")
