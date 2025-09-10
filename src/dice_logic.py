import random
import math

def roll_dice(number_of_dice):
    """Simulates rolling a specified number of d6 dice."""
    rolls = []
    for _ in range(number_of_dice):
        roll = random.randint(1, 6)
        rolls.append(roll)
    return rolls

def filter_dice(arr_dices,number_of_fillter):
    """Clear the value that less than condition"""
    filltered_list = [dice for dice in arr_dices if dice >= number_of_fillter]
    return len(filltered_list)

def cal_chance_single(num_dices,num_plus):
    diceFace = 6
    results = ((diceFace - num_plus) + 1)  / 6
    print((diceFace - num_plus) + 1)
    print(math.pow(6,num_dices))
    print(results)
    #Make it percentage
    percen = (results*100)
    return percen