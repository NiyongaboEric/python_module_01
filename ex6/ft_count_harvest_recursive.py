def ft_count_harvest_recursive():
    i = 1

    def helper_recursive(i):
        if i == harvest_count + 1:
            return print("Harvest time!")
        print(f"Day {i}")
        i += 1
        return helper_recursive(i)
    harvest_count = int(input("Days until harvest: "))
    return helper_recursive(i)
