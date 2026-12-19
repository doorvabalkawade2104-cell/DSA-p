"""Common hash functions (each maps a key to a bucket index 0..m-1)."""


def division_hash(key: int, m: int) -> int:
    """h(k) = k mod m  (choose m as a prime not close to a power of 2)."""
    return key % m


def multiplication_hash(key: int, m: int, A: float = 0.6180339887) -> int:
    """h(k) = floor(m * frac(k * A))  (Knuth's suggested A = (sqrt(5)-1)/2)."""
    return int(m * ((key * A) % 1))


def mid_square_hash(key: int, m: int) -> int:
    """Square the key, take the middle digits."""
    sq = str(key * key)
    mid = len(sq) // 2
    digits = len(str(m - 1))
    start = max(0, mid - digits // 2)
    return int(sq[start:start + digits]) % m


def folding_hash(key: int, m: int, chunk: int = 2) -> int:
    """Split digits into chunks, add them up."""
    s, total = str(key), 0
    for i in range(0, len(s), chunk):
        total += int(s[i:i + chunk])
    return total % m


def string_polynomial_hash(s: str, m: int, base: int = 31) -> int:
    """h(s) = (s0*b^(n-1) + ... + s(n-1)) mod m  (Horner's rule)."""
    h = 0
    for ch in s:
        h = (h * base + ord(ch)) % m
    return h


def djb2_hash(s: str, m: int) -> int:
    """Dan Bernstein's djb2 string hash."""
    h = 5381
    for ch in s:
        h = ((h << 5) + h + ord(ch)) & 0xFFFFFFFF
    return h % m


if __name__ == "__main__":
    m = 11
    print("Division       (12345):", division_hash(12345, m))
    print("Multiplication (12345):", multiplication_hash(12345, m))
    print("Mid-square      (1234):", mid_square_hash(1234, 100))
    print("Folding      (1234567):", folding_hash(1234567, m))
    for word in ("apple", "banana", "cherry"):
        print(f"{word:7} polynomial={string_polynomial_hash(word, m):2}  djb2={djb2_hash(word, m):2}")
