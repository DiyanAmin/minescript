import m
import sys
from keyboard import is_pressed as ip
from mouse import is_pressed as ipm
from time import sleep
m.options.legacy_dict_return_values = True

if len(sys.argv)==1:
    block = m.player_get_targeted_block(1000)[0]
    m.execute(f'tp @s {block[0]} {block[1]+1} {block[2]}')
elif sys.argv[1]=='listen':
    m.echo('Listening..')
    if sys.argv[2]=='keepY':
        m.echo('Keeping Y position.')
        while not ip('t'):
            if ipm('right'):
                block = m.player_get_targeted_block(1000)[0]
                m.execute(f'tp @s {block[0]} {m.player_position()[1]} {block[2]}')
                sleep(0.5)
        m.echo('done')  

    else:
        while not ip('t'):
            if ipm('right'):
                block = m.player_get_targeted_block(1000)[0]
                m.execute(f'tp @s {block[0]} {block[1]+1} {block[2]}')
                sleep(0.5)
        m.echo('done')

else:
    m.echo('Invalid argument')