import m
from time import sleep
import pyautogui as pg
import sys
from keyboard import is_pressed as ip
m.options.legacy_dict_return_values = True

process = sys.argv[1]

if process=='prison':
    server = sys.argv[2]

    if server!='complex' or server!='c':
        while True:
            #Automated Mining Code

            m.player_press_attack(True)
            m.echo(m.player_inventory())

    elif server=='complex' or server=='c':
        m.player_press_attack(True)
        sleep(10)
        m.execute('rankupmax')

elif process=='trade':
    m.execute(r'\hold shift')

elif process=='kill':
    m.echo('hi')
    ent = m.entities()
    m.echo(ent)

elif process=='spell':
    while not ip('t'):
        try:
            hand = m.player_hand_items()['main_hand']['item']
        except TypeError:
            continue

        if hand=='minecraft:potion':
            if ip('x'):
                m.player_press_use()
                m.player_press_attack()
                m.player_press_attack()

        sleep(0.5)

else:
    m.echo('Unknown process')
