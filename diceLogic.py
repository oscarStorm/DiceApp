import random


def roll_die(font, sides=6):
    eye1 = random.randint(1, sides)
    eye2 = random.randint(1, sides)

    eyeTotal = eye1 + eye2

    surface = font.render(str(eyeTotal), True, (250, 1, 20))

    return surface, eyeTotal, eye1, eye2
