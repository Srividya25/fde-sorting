from sort import sort

cases = [
    {"width": 10, "height": 10, "length": 10, "mass": 1},          # STANDARD
    {"width": 100, "height": 100, "length": 100, "mass": 1},       # SPECIAL (bulky by volume)
    {"width": 150, "height": 10, "length": 10, "mass": 1},         # SPECIAL (bulky by dimension)
    {"width": 10, "height": 10, "length": 10, "mass": 20},         # SPECIAL (heavy)
    {"width": 150, "height": 150, "length": 1, "mass": 25},        # REJECTED (both)
]
for i, c in enumerate(cases, 1):
    print(f"Case {i}: {c} -> {sort(**c)}")