from collections import defaultdict

# Compute cumulative frequency
def cumulative_freq(freq):
    cf = {}
    total = 0
    for b in sorted(freq):
        cf[b] = total
        total += freq[b]
    return cf

# Arithmetic Encoding
def arithmetic_coding(data, radix=10):
    freq = defaultdict(int)

    # Frequency count
    for ch in data:
        freq[ch] += 1

    cf = cumulative_freq(freq)

    base = len(data)
    lower = 0
    pf = 1

    for ch in data:
        lower = lower * base + cf[ch] * pf
        pf *= freq[ch]

    upper = lower + pf

    power = 0
    temp_pf = pf

    while temp_pf > 0:
        temp_pf //= radix
        if temp_pf == 0:
            break
        power += 1

    enc = (upper - 1) // (radix ** power)

    return enc, power, freq

# Arithmetic Decoding
def arithmetic_decoding(enc, radix, power, freq):
    enc *= radix ** power

    base = sum(freq.values())
    cf = cumulative_freq(freq)

    # Reverse lookup
    dict_cf = {}
    for k, v in cf.items():
        dict_cf[v] = k

    decoded = ""

    for i in range(base - 1, -1, -1):
        power_val = base ** i
        div = enc // power_val

        # Find symbol
        symbol = None
        for k in cf:
            if cf[k] <= div < cf[k] + freq[k]:
                symbol = k
                break

        fv = freq[symbol]
        cv = cf[symbol]

        enc = (enc - power_val * cv) // fv

        if symbol is None:
            raise ValueError("Decoding error: symbol not found")
        decoded += symbol

    return decoded


# Main
radix = 10
strings = [
    "DABDDB",
    "DABDDBBDDBA",
    "ABRACADABRA",
    "TOBEORNOTTOBEORTOBEORNOT"
]

for s in strings:
    enc, power, freq = arithmetic_coding(s, radix)
    dec = arithmetic_decoding(enc, radix, power, freq)

    print(f"Input: {s}")
    print(f"Encoded: {enc} * {radix}^{power}")
    print(f"Decoded: {dec}")
    print()

    if s != dec:
        raise RuntimeError("Decoding failed!")
