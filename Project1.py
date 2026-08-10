#Create a DMN and TPN seesaw 
#resoponds to cognitive tasks accordingly
dmn_activity = 100
tpn_activity = 0

import random

dmn_history = []
tpn_history = []

for second in range(20):
    random_number = random.randint(1, 10) #random number<5 indicates cognitive task is being performed 
    print(random_number)

    if random_number <= 5:
        dmn_activity -= 10
        tpn_activity += 10
    else:
        tpn_activity -= 10
        dmn_activity += 10

    dmn_history.append(dmn_activity)
    tpn_history.append(tpn_activity)

print ("dmn_activity:", dmn_activity)
print ("tpn_activity:", tpn_activity)

def average_dmn_activity(history):
    return sum(history) / len(history)

print("average_dmn_activity:", average_dmn_activity(dmn_history))