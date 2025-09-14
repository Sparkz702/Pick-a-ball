import random

def pick_ball_experiment():
    # defining our balls as lists
    balls = ['Blue', 'Red', 'Green']

    # randomly picking a ball
    result = random.choice(balls)

    # Finding the probability of picking a Red ball
    pro = balls.count('Red') / len(balls)
    print("Probability of Picking Red Ball is:", pro)

    # checking if red ball was picked
    if result == 'Red':
        return 'Red Ball was Picked'
    else:
        return 'Better Luck Next Time'

# Run the experiment
res = pick_ball_experiment()
print(res)
