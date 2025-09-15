from typing import Literal
Stack = Literal["STANDARD", "SPECIAL", "REJECTED"]

def sort(width: float, height: float, length: float, mass: float) -> Stack:
    """
    Returns the stack for a package given dimensions (cm) and mass (kg).

    - Bulky if volume >= 1_000_000 cm³ OR any dimension >= 150 cm
    - Heavy if mass >= 20 kg
    - REJECTED if both heavy and bulky
    - SPECIAL if heavy OR bulky
    - STANDARD otherwise
    """
    for name, value in {"width": width, "height": height, "length": length, "mass": mass}.items():
        if value < 0:
            raise ValueError(f"{name} must be non-negative, got {value!r}")

    volume = width * height * length
    bulky = (volume >= 1_000_000) or (width >= 150 or height >= 150 or length >= 150)
    heavy = mass >= 20

    # required ternary operator
    return "REJECTED" if (heavy and bulky) else ("SPECIAL" if (heavy or bulky) else "STANDARD")