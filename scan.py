import m
import math
import sys
from msf import find_veins,get_sphere_blocks
m.options.legacy_dict_return_values = True

x,y,z = m.player_position()[0],m.player_position()[1],m.player_position()[2]
blocks1 = m.getblocklist(get_sphere_blocks(x,y,z,32))
block_cords = get_sphere_blocks(x,y,z,32)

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
               'oak_planks',
               'nether_sprouts',
               'shroomlight',
               'warped_fungus',
               'warped_roots',
               'warped_nylium',
               'netherrack',
               'glowstone']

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
    'warped_stem',
    'fire'
]

ignore_blocks_with_states = []
for i in ignore_blocks_with_states_raw:
    ignore_blocks_with_states.append(i+'[')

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

args = len(sys.argv)-1

if args==1:
    block_name = sys.argv[1]
    if block_name in blocks.keys():
        matches = find_veins(blocks[block_name])

        vein = 1
        for i in matches:
            match = matches[vein-1]
            m.echo(f'Vein {vein}: {match[0]}, {match[1]}, {match[2]}')
            vein+=1
    else:
        valid = False
        valids = []
        for i in list(blocks.keys()):
            if i.startswith(sys.argv[1]):
                valids.append(i)
                valid = True

        if valid:
            m.echo(f'Found {sys.argv[1]} at:')
            for i in valids:
                m.echo(blocks[i])

        if not valid:
            m.echo(f'No match found. Checking for {block_name} ore')
            block_name+='_ore'
            if block_name in blocks.keys():
                matches = find_veins(blocks[block_name])

                vein = 1
                for i in matches:
                    match = matches[vein-1]
                    m.echo(f'Vein {vein}: {match[0]}, {match[1]}, {match[2]}')
                    vein+=1
            else:
                m.echo('No match found.')

elif args==2:
    block_name = sys.argv[1]
    if block_name in blocks.keys():
        global cords
        cords = find_veins(blocks[block_name])
    try:
        index = int(sys.argv[2])-1
        m.echo(cords[index])
    except ValueError:
        m.echo('Unknown Index')   

else:
    m.echo(blocks)