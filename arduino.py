import m
from msf import get_sphere_blocks,find_veins
import serial
from keyboard import is_pressed as ip
import pyperclip
import sys
m.options.legacy_dict_return_values = True

ser = serial.Serial('COM3')

job = sys.argv[1]
if job=='xray':
    ignore_list_raw = ['air',
                'grass_block[snowy=false]',
                'dirt',
                'short_grass',
                'stone',
                'granite',
                'diorite',
                'bush',
                'andesite',
                'gravel',
                'bedrock',
                'cave_air'
                'oak_planks']

    ignore_list = []
    for i in ignore_list_raw:
        ignore_list.append(f'minecraft:{i}')

    ignore_blocks_with_states_raw = [
        'glow_lichen',
        'water',
        'deepslate',
        'lava',
        'note_block',
        'observer',
        'waxed_copper_bulb',
        'oak_log',
        'birch_log',
        'birch_leaves',
        'oak_leaves',
        'oak_fence'
    ]

    ignore_blocks_with_states = []
    for i in ignore_blocks_with_states_raw:
        ignore_blocks_with_states.append(i+'[')

    m.echo('Successfully Loaded constants. Starting Scan')

    selected_ore_index = 0
    deepslate_toggle = False

    ore_types = ['iron_ore','ancient_debris','diamond_ore', 'coal_ore', 'copper_ore', 'emerald_ore','gold_ore','lapis_ore','redstone_ore','nether_gold_ore']
    deepslates = [f'deepslate_{ore}' for ore in ore_types]

    selected_ore = ore_types[selected_ore_index]

    running = True

    while running:
        inp = ser.readline().decode().strip()
        if inp:
            x,y,z = m.player_position()[0],m.player_position()[1],m.player_position()[2]
            blocks1 = m.getblocklist(get_sphere_blocks(x,y,z,32))
            block_cords = get_sphere_blocks(x,y,z,32)

            from collections import defaultdict

            blocks2 = defaultdict(list)

            for block, coords in zip(blocks1, block_cords):
                if block not in ignore_list:
                    blocks2[block.removeprefix('minecraft:')].append(coords)

            blocks = {}
            val= 0

            for name, coords in blocks2.items():
                if not any(name.startswith(prefix) for prefix in ignore_blocks_with_states):
                    blocks[name] = coords
            try:
                if inp=='btn4':
                    selected_ore_index-=1
                    if not deepslate_toggle:
                        selected_ore = ore_types[selected_ore_index]
                    else:
                        selected_ore = deepslates[selected_ore_index]
                    m.echo(f'Ore type: {selected_ore}')
                    ser.write((selected_ore + '\n').encode())

                elif inp=='btn3':
                    selected_ore_index+=1
                    if not deepslate_toggle:
                        selected_ore = ore_types[selected_ore_index]
                    else:
                        selected_ore = deepslates[selected_ore_index]
                    m.echo(f'Ore type: {selected_ore}')
                    ser.write((selected_ore + '\n').encode())
            
                elif inp=='btn5':
                    if deepslate_toggle:
                        deepslate_toggle=False
                        m.echo('Deepslate ores: OFF')
                        if selected_ore.startswith('deepslate_'):
                            selected_ore = selected_ore.removeprefix('deepslate_')
                            ser.write((selected_ore + '\n').encode())
                    else:
                        deepslate_toggle=True
                        m.echo('Deeplsate ores: ON')
                        if not selected_ore.startswith('deepslate_'):
                            selected_ore = 'deepslate_'+selected_ore
                            ser.write((selected_ore + '\n').encode())
            except IndexError:
                selected_ore_index=0
                selected_ore='iron_ore'
                m.echo('Selected Ore: iron_ore')
                ser.write((selected_ore + '\n').encode())

            if inp=='btn2':
                if selected_ore!='':
                    m.echo(f'Scanning for {selected_ore}')
                    if selected_ore in list(blocks.keys()):
                        matches = find_veins(blocks[selected_ore])

                        vein = 1
                        for i in matches:
                            if vein==6:
                                break
                            match = matches[vein-1]
                            m.echo(f'Vein {vein}: {match[0]}, {match[1]}, {match[2]}')
                            pyperclip.copy(f'{match[0]} {match[1]} {match[2]}')
                            vein+=1
                    else:
                        m.echo('No match found.')

                else:
                    m.echo('Please Select Ore type.')

            elif inp=='btn1':
                running = False

elif job=='hacks':
    running  = True
    while running:
        inp  = ser.readline().decode().strip()
        if inp:
            if inp=='btn1':
                running=False

            elif inp=='btn5':
                m.execute('\\get')

            elif inp=='btn4':
                m.execute('\\track near')

            elif inp=='btn3':
                m.execute('\\warp listen keepY')

            else:
                m.echo(f'Unknown command: {inp}')

m.echo('Stopped')
ser.close()