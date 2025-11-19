import math


def isprime(n: int) -> bool:
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limit = math.isqrt(n)
    for i in range(3, limit + 1, 2):
        if n % i == 0:
            return False
    return True


def main():
    print("--- Tests de la fonction isprime ---")
    tests = [-5, 0, 1, 2, 3, 17, 97, 4, 9, 15, 100]

    for t in tests:
        print(f"isprime({t}) : {isprime(t)}")


if __name__ == "__main__":
    main()
