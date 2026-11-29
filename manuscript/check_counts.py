from fractions import Fraction
from math import isqrt, prod


def factor(number):
    remainder = number
    factors = {}
    for candidate in range(2, isqrt(number) + 1):
        if candidate * candidate > remainder:
            break
        while remainder % candidate == 0:
            factors[candidate] = factors.get(candidate, 0) + 1
            remainder //= candidate
    if remainder > 1:
        factors[remainder] = 1
    return factors


def main():
    limit = 10_000
    thresholds = (Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5))
    cutoffs = (1, 2, 3, 4)
    proper_divisors = [[] for _ in range(limit + 1)]
    sigma = list(range(limit + 1))
    for divisor in range(1, limit // 2 + 1):
        for multiple in range(2 * divisor, limit + 1, divisor):
            proper_divisors[multiple].append(divisor)
            sigma[multiple] += divisor

    primes = []
    complement = [False] * (limit + 1)
    primitive_count = 0
    component_counts = dict.fromkeys(thresholds, 0)
    mismatch_counts = dict.fromkeys(thresholds, 0)
    companion_counts = dict.fromkeys(thresholds, 0)
    for number in range(2, limit + 1):
        factors = factor(number)
        largest = max(factors)
        if factors == {number: 1}:
            primes.append(number)
        radical = prod(factors)
        square_root = prod(prime ** (exponent // 2) for prime, exponent in factors.items())
        component = max(prime ** (exponent + 1) for prime, exponent in factors.items())
        smallest_component = min(prime ** (exponent + 1) for prime, exponent in factors.items())
        assert radical >= Fraction(number, square_root**2)
        assert component <= largest**2 * square_root**2
        complement[number] = largest**2 >= number
        for threshold in thresholds:
            in_component_set = component < threshold * radical
            in_companion_set = smallest_component < threshold * radical
            component_counts[threshold] += in_component_set
            companion_counts[threshold] += in_companion_set
            if in_component_set == complement[number]:
                mismatch_counts[threshold] += 1
                assert min(1, threshold) * number <= largest**2 * square_root**4
                assert largest**2 <= max(1, threshold) * number
            assert not in_component_set or largest**2 < threshold * number
            for cutoff in cutoffs:
                if square_root <= cutoff and number > cutoff**6 / threshold:
                    if largest**2 < threshold * number / cutoff**2:
                        assert in_component_set
                    if min(factors) <= cutoff:
                        assert in_companion_set

        is_primitive = sigma[number] >= 2 * number and all(
            sigma[divisor] < 2 * divisor for divisor in proper_divisors[number]
        )
        assert is_primitive == (
            sigma[number] >= 2 * number
            and all(sigma[number // prime] < 2 * (number // prime) for prime in factors)
        )
        if is_primitive:
            primitive_count += 1
            for prime, exponent in factors.items():
                abundancy = Fraction(sigma[number], number)
                assert 2 <= abundancy < 2 + Fraction(2, prime**exponent)

    by_pairs = [0] * (limit + 1)
    for prime in primes:
        for cofactor in range(1, min(prime, limit // prime) + 1):
            by_pairs[prime * cofactor] += 1
    assert by_pairs == complement

    print(f"Exact arithmetic on 2 <= n <= {limit}: pair representation, mismatch bounds, companion inclusion, and prime-step bounds hold.")
    print(f"Thresholds lambda in {{{', '.join(map(str, thresholds))}}}; fixed cutoffs T in {cutoffs}.")
    print("B_lambda(10000): " + ", ".join(f"lambda={threshold}: {component_counts[threshold]}" for threshold in thresholds))
    print("Symmetric difference with F(10000): " + ", ".join(f"lambda={threshold}: {mismatch_counts[threshold]}" for threshold in thresholds))
    print("A_lambda(10000): " + ", ".join(f"lambda={threshold}: {companion_counts[threshold]}" for threshold in thresholds))
    print(f"C(10000): {primitive_count}.")


if __name__ == "__main__":
    main()
