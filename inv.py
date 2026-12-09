import m
from diyanLib.data import json_handler
import sys
from keyboard import is_pressed as ip
m.options.legacy_dict_return_values = True

todo = sys.argv[1]
file = json_handler('jsons\\inv_info')

if todo=='target':
    item = sys.argv[2]
    if not item.startswith('minecraft.') and not item.endswith('$$'):
        m.echo(f'Item is not in vanilla Minecraft. Using minecraft:{item}. To remove this, add $$ at the end of item name.')
        item = f'minecraft:{item}'

    count = int(sys.argv[3])
    m.echo(f'Starting target of {count} for {item}')

    info = {'item':item,'target':count,'found':False,'half':False,"doing":'target'}

    while not ip('t'):
        items={}
        for i in m.player_inventory():
            try:
                if i['item'] not in list(items.keys()):
                    items[i['item']] = i['count']
                else:
                    items[i['item']] = items[i['item']]+i['count']
            except KeyError:
                m.echo(f'Error occurred. Skipping {i['item']}')
                continue

        if item in list(items.keys()):
            info['found']=True
            if items[item] >= count:
                m.echo('Target Reached!')
                break
            elif items[item]>=(count/2):
                if not info['half']:
                    m.echo('Halfway there!')
                info['half']=True
                
        file.save(info)

    m.echo('Done.')

elif todo=='info':
    info = file.get()
    if info!={}:
        m.echo(f'Doing: {info["doing"]}\nItem: {info["item"]}\nTarget to reach: {info["target"]}\nIs in inventory: {info["found"]}\nHalfway there: {info["half"]}.')
    else:
        m.echo('No data')