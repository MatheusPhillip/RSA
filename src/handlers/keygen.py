from src.algorithms.math_utils import find_coprime, mod_inverse

def generate_keys(odd_value_1: int, odd_value_2: int):
    n = odd_value_1 * odd_value_2
    phi = (odd_value_1 - 1) * (odd_value_2 - 1)

    coprime = find_coprime(phi)

    mod_inverse_coprime = mod_inverse(coprime, phi)

    return (coprime, n), (mod_inverse_coprime, n)

    
        