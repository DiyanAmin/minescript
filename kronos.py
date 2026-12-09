import m
from keyboard import is_pressed as ip
from mouse import is_pressed as ipm
from time import sleep

m.options.legacy_dict_return_values=True

m.execute("give @s clock[minecraft:item_name='Time Controller']")

frozen=False
sped_up=False

while not ip('t'):
    try:
        item = m.player_hand_items()['main_hand']['item']
    except TypeError:
        pass

    if ipm("right") and item=='minecraft:clock':
        if not frozen:
            m.execute('/tick freeze')
            # m.echo('Game Frozen')
            frozen=True
        else:
            m.execute('/tick unfreeze')
            # m.echo('Game unfrozen')
            frozen=False

    elif ipm('middle') and item=='minecraft:clock':
        m.execute('/tick step')
        # m.echo('Stepping 1 tick.')

    elif ipm('left') and item=='minecraft:clock':
        if not sped_up:
            m.execute('/tick rate 9999.99')
            # m.echo('Game is sped up.')
            sped_up=True
        else:
            m.execute('/tick rate 20')
            # m.echo('Game is normal.')
            sped_up=False

    sleep(0.075)

m.execute("clear @s minecraft:clock[minecraft:item_name='Time Controller']")