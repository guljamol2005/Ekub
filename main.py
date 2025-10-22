def gcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a: int, b: int) -> int:
    a_abs, b_abs = abs(a), abs(b)
    if a_abs == 0 and b_abs == 0:
        return 0
    return (a_abs // gcd(a_abs, b_abs)) * b_abs

if __name__ == "__main__":
    x = 48
    y = 18
    print("EKUB:", gcd(x, y))
    print("EKUK:", lcm(x, y))
