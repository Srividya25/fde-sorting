from sort import sort

def run():
    cases = [
        ("STANDARD small", (10, 10, 10, 1), "STANDARD"),
        ("Bulky by volume boundary", (100, 100, 100, 1), "SPECIAL"),
        ("Bulky by dimension boundary", (149.9999, 149.9999, 150, 1), "SPECIAL"),
        ("Bulky by single dimension = 150", (150, 1, 1, 19.9999), "SPECIAL"),
        ("Heavy boundary", (1, 1, 1, 20), "SPECIAL"),
        ("Both: heavy + bulky by dimension", (200, 1, 1, 20), "REJECTED"),
        ("Both: heavy + bulky by volume", (100, 100, 100, 25), "REJECTED"),
        ("STANDARD just below volume threshold", (100, 100, 99.9, 19.9), "STANDARD"),
    ]
    for name, args, expected in cases:
        got = sort(*args)
        print(f"{name}: args={args} -> got={got}, expected={expected}")
        assert got == expected, f"Failed: {name}: got {got}, expected {expected}"

    # Negative input should raise
    try:
        sort(-1, 1, 1, 1)
    except ValueError:
        print("Negative input: correctly raised ValueError")
    else:
        raise AssertionError("Expected ValueError for negative input")

    print("All tests passed.")

if __name__ == "__main__":
    run()