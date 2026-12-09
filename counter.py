import m
from keyboard import is_pressed as ip
from time import sleep
from diyanLib.utils import convert_to_perc

m.options.legacy_dict_return_values = True

counter = 0
prob = 0
observations = 0

while not ip('t'):
    try:
        held = m.player_hand_items()['main_hand']['item']
    except TypeError:
        continue
    if held=='minecraft:iron_axe':
        counter+=1
        m.echo(f'Counter incremented: {counter}\nObservations: {observations}')

    if ip('x'):
        counter=0
        m.echo('Counter reset.')

    cobble_gen1 = m.getblock(5,60,-3)
    cobble_gen2 = m.getblock(4,60,-3)

    if cobble_gen1=='minecraft:air':
        observations+=1
        m.echo('Cobble Gen 1 Broken')
    elif cobble_gen2=='minecraft:air':
        observations+=1
        m.echo('Cobble Gen 2 Broken')
    else:
        pass
    
    sleep(2)

try:
    prob = observations/counter
except ZeroDivisionError:
    prob=0
m.echo(f'Probability: {convert_to_perc(prob)}')