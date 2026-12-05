def ft_count_harvest_iterative():
    harvest_count = int(input("Days until harvest: "))
    i = 1
    while i < harvest_count + 1:
        print(f"Day {i}")
        i += 1
    print("Harvest time!")
