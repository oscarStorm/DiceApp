import sys
import pygame
import diceLogic
import random


def prerolls():
    player_rolls = []
    for player in range(1, num_players + 1):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)

        dieSum = die1 + die2
        if dieSum in player_rolls:
            while True:
                die1 = random.randint(1, 6)
                die2 = random.randint(1, 6)
                dieSum = die1 + die2
                if dieSum not in player_rolls:
                    break

        player_rolls.append(dieSum)
        print(f"Player {player} rolled: {dieSum}")


while True:
    try:
        num_players = int(input("How many players? (1-4): "))
        if 2 <= num_players <= 4:
            prerolls()
            break
        else:
            print("Please enter a number between 2 and 4")
    except ValueError:
        print("Please enter a valid number")


pygame.init()

soundfile_1 = "assets/applause.mp3"
soundfile_2 = "assets/bell.mp3"
soundfile_3 = "assets/dice_roll.mp3"
sound1 = pygame.mixer.Sound(soundfile_1)
sound2 = pygame.mixer.Sound(soundfile_2)
sound3 = pygame.mixer.Sound(soundfile_3)


# Screen setup
WIDTH, HEIGHT = 1280, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Settlers Dice!")
clock = pygame.time.Clock()
waiting_msg = "Roll!"
turns = 0
font = pygame.font.Font("assets/Chopsic.otf", 150)
smallfont = pygame.font.Font("assets/Chopsic.otf", 20)
eyesString = font.render(waiting_msg, True, (250, 200, 180))
counter = {2: 0, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0, 9: 0, 10: 0, 11: 0, 12: 0}
eyes1 = 0
eyes2 = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            sound3.play()
            eyesString, rolls, eyes1, eyes2 = diceLogic.roll_die(font)
            turns += 1
            if rolls == 7:
                sound2.play()
            if rolls == 2 or rolls == 12:
                sound1.play()
            print(turns)
            if rolls in counter:
                counter[rolls] += 1

    screen.fill((30, 30, 30))  # Clear screen

    turns_string = font.render("turn: " + str(turns), True, (245, 200, 100))

    y_offset = 20
    for number in range(2, 13):
        # Create text for each number and its count
        count_text = smallfont.render(
            f"{number}: {counter[number]}", True, (200, 200, 200)
        )
        count_rect = count_text.get_rect(topleft=(20, y_offset))
        screen.blit(count_text, count_rect)
        y_offset += 65  # Space between lines

    dice_string = smallfont.render(
        str(eyes1) + "    +   " + str(eyes2), True, (245, 200, 100)
    )

    turns_rect = turns_string.get_rect(center=(WIDTH / 2, HEIGHT - 100))
    eyes_rect = dice_string.get_rect(center=(WIDTH / 2, HEIGHT - 600))
    text_rect = eyesString.get_rect(center=(WIDTH / 2, HEIGHT / 2))

    clock.tick(60)
    screen.blit(dice_string, eyes_rect)
    screen.blit(turns_string, turns_rect)
    screen.blit(eyesString, text_rect)
    pygame.display.flip()

pygame.quit()
sys.exit()
