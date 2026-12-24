from math import comb, factorial, gcd, isqrt


def ordered_bell(maximum):
    values = [1]
    for size in range(1, maximum + 1):
        values.append(sum(comb(size, used) * values[size - used]
                          for used in range(1, size + 1)))
    return values


def stirling_transform(maximum):
    row = [1]
    values = [1]
    for size in range(1, maximum + 1):
        row = [0] + [(blocks * row[blocks] if blocks < len(row) else 0)
                     + row[blocks - 1] for blocks in range(1, size + 1)]
        values.append(sum(factorial(blocks) * count
                          for blocks, count in enumerate(row)))
    return values


def coefficients(modulus, cutoff):
    return [sum((-1) ** (blocks - base) * comb(blocks, base)
                for blocks in range(base, cutoff + 1)) % modulus
            for base in range(cutoff + 1)]


def check():
    maximum_index = 413
    values = ordered_bell(2 * maximum_index)
    assert values[:81] == stirling_transform(80)
    even = values[::2]
    assert even[:5] == [1, 3, 75, 4683, 545835]
    assert [value % 23 for value in even[1:12]] == [3, 6, 14, 22, 5, 3, 10, 2, 4, 5, 0]
    primes = [prime for prime in range(2, 200)
              if all(prime % trial for trial in range(2, isqrt(prime) + 1))]
    for prime in primes:
        residues = [value % prime for value in even]
        squares = {base ** 2 % prime for base in range(1, prime)}
        period = len(squares)
        assert period == (1 if prime == 2 else (prime - 1) // 2)
        assert all(residues[index] == residues[index + period]
                   for index in range(1, maximum_index + 1 - period))
        for onset in {1, 2, 17, 2 * period + 1}:
            for shift in range(1, period):
                assert any(residues[index] != residues[index + shift]
                           for index in range(onset, maximum_index + 1 - shift))
        if prime > 2:
            inverse = pow(2, -1, prime)
            weights = [pow(inverse, base, prime) for base in range(1, prime)]
            assert all(value % prime == sum(weight * pow(base, power, prime)
                                             for base, weight in enumerate(weights, 1)) % prime
                       for power, value in enumerate(values[1:], 1))
            paired = [(base ** 2 % prime, (weights[base - 1] + weights[prime - base - 1]) % prime)
                      for base in range(1, period + 1)]
            assert {frequency for frequency, _ in paired} == squares
            assert sum(weight != 0 for _, weight in paired) * 2 > period or prime == 3
            assert all(residues[index] == sum(weight * pow(frequency, index, prime)
                                               for frequency, weight in paired) % prime
                       for index in range(1, maximum_index + 1))
    assert coefficients(9, 5) == [0, 3, 3, 7, 5, 1]
    assert coefficients(32, 7) == [0, 4, 20, 22, 8, 16, 26, 1]
    assert all(value % 9 == 3 for value in even[1:])
    assert even[1] % 32 == 3 and all(value % 32 == 11 for value in even[2:])
    assert all(value % 72 == 3 for value in even[1:])
    assert gcd(even[3] - even[2], even[4] - even[3]) == 288
    assert all((right - left) % 288 == 0 for left, right in zip(even[2:], even[3:]))
    print('Integer recurrences agree through F_80; initial values and the period-11 block modulo 23 agree.')
    print(f'{len(primes)} primes through 199: periods and shorter-shift exclusions on finite windows through a({maximum_index}).')
    print(f'Odd primes through 199: power sums through F_{2 * maximum_index} and paired sums through a({maximum_index}).')
    print('Modulo 9, 32 and 72 congruences through a(413); first two tail differences have gcd 288.')
    from math import lcm
    for modulus in range(1, 401):
        rest, period, pure, onset = modulus, 1, True, 1
        for p in primes + [i for i in range(200, 401) if all(i % j for j in range(2, isqrt(i)+1))]:
            if rest % p:
                continue
            e = 0
            while rest % p == 0:
                e += 1
                rest //= p
            onset = max(onset, (e + 1) // 2)
            if p == 2:
                local, limit = 2**max(0, e-5), 3
            elif p == 3:
                local, limit = 3**max(0, e-2), 4
            else:
                local, limit = p**(e-1) * ((p-1)//2), 2
            period = lcm(period, local)
            pure = pure and e <= limit
        assert rest == 1 and onset + 2 * period <= len(even)
        r = [v % modulus for v in even]
        assert r[onset:-period] == r[onset+period:]
        assert (r[1:-period] == r[1+period:]) == pure
        for shift in range(1, period):
            assert r[onset:][:period] != r[onset+shift:][:period]
    assert even[28] % 243 == 165
    print('Moduli 1 through 400 agree through a(413) with the period and start criteria.')
    print('On each tested tail, every smaller positive shift fails within two blocks.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without Python optimization so assertions are enabled.')
    check()
