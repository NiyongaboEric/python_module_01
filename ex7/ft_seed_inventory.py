def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    capitalize_seed = seed_type.capitalize()
    if unit == "packets":
        print(f"{capitalize_seed} seeds: {quantity} packets available")
    elif unit == "grams":
        print(f"{capitalize_seed} seeds: {quantity} grams total")
    elif unit == "area":
        print(f"{capitalize_seed} seeds: covers {quantity} square meters")
    else:
        print("Unknown unit type")
