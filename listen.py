import m
from keyboard import is_pressed as ip
from mouse import is_pressed as ipm
from time import sleep
import sys

m.options.legacy_dict_return_values=True

obj = sys.argv[1]

if obj=='orbital':
    while not ip('t'):
        try:
            item = m.player_hand_items()['main_hand']['item']
        except TypeError:
            continue

        if ipm('right') and item=='minecraft:fishing_rod':
            try:
                x = m.player_get_targeted_block(100000000)[0][0]
                y = m.player_get_targeted_block(100000000)[0][1] + 50
                z = m.player_get_targeted_block(100000000)[0][2]
            except TypeError:
                continue

            cords = m.msf.orbital_strike_coords(x,z,[i for i in range(3,80,5)],50)

            m.execute(f'summon tnt {x} {y} {z}')
            for i in cords:
                for k in i:
                    m.execute(f'summon tnt {k[0]} {y} {k[1]}')

                    
        elif ipm() and item=='minecraft:fishing_rod':
            m.execute("/clear @s minecraft:fishing_rod[minecraft:item_name='Orbital Strike Canon Mk.1'] 1")

            try:
                x = m.player_get_targeted_block(100000000)[0][0]
                z = m.player_get_targeted_block(100000000)[0][2]
            except TypeError:
                continue

            y=400

            #Stab Shot
            while y!=-64:
                for i in range(5):
                    m.execute(f'/summon tnt {x} {y} {z} {{Fuse:0}}')
                y-=1

        sleep(0.05)

elif obj=='mob':
    mob:str = m.msf.get_json(-1)['Mob Orbital']['mob']
    mob_amt = m.msf.get_json(-1)['Mob Orbital']['amount']

    while not ip('t'):
        try:
            x = m.player_get_targeted_block(100000000)[0][0]
            y = m.player_get_targeted_block(100000000)[0][1]+1
            z = m.player_get_targeted_block(100000000)[0][2]

            item = m.player_hand_items()['main_hand']['item']
        except TypeError:
            continue

        if ipm('right') and item=='minecraft:fishing_rod':

            for i in range(mob_amt):
                m.execute(f'summon {mob} {x} {y} {z}')

            m.execute(f"clear @s minecraft:fishing_rod[item_name='{mob.capitalize()} Orbital'] 1")

elif obj=='rod':
    while not ip('t'):
        try:
            item=m.player_hand_items()['main_hand']['item']
        except TypeError:
            continue

        if ipm('right') and item=='minecraft:waxed_lightning_rod':

            m.execute("/playsound minecraft:entity.warden.sonic_boom player @a ~ ~ ~ 1 1")

            for i in range(100):
                m.execute(f"/particle minecraft:sonic_boom ^ ^1 ^{i+1} 0 0 0 0 1 force @a")
                m.execute(f"/execute positioned ^ ^1 ^{i+1} run execute as @e[distance=..1] run damage @s 10 minecraft:sonic_boom")

        elif ipm('left') and item=='minecraft:waxed_lightning_rod':
            try:
                x = m.player_get_targeted_block(100000000)[0][0]
                y = m.player_get_targeted_block(100000000)[0][1]+1
                z = m.player_get_targeted_block(100000000)[0][2]
            except TypeError:
                continue

            for i in range(100):
                m.execute(f'summon warden {x} {y} {z}')



else:
    m.echo('Usage: listen <orbital|mob|rod>')