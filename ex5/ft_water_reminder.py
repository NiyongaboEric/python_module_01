def ft_water_reminder():
    wr = int(input("Days since last watering: "))
    if (wr > 2):
        print("Water the plants!")
    else:
        print("Plants are fine")
