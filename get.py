import sys
import m
import customtkinter as ctk#type:ignore

def block(): # type: ignore
    try:
        block = m.player_get_targeted_block(10000)
        data_name = block[3].removeprefix('minecraft:')
        data_name = data_name.split('[')[0]
        data_name = data_name.split('_')
        name = ''
        for i in data_name:
            name+=f"{i.capitalize()} "

        return [block[0],name]
    except TypeError:
        m.echo('None Found')
        return None

def entity():
    try:
        ent_data = m.player_get_targeted_entity(100)
        d_position = ent_data['position']
        position = []
        for i in d_position:
            position.append(int(i))
        d_type:str = ent_data['type'].strip('entity.')
        d_type = d_type.split('.')[1]
        d_type = d_type.split('_')#type:ignore
        ent_type = ''
        for i in d_type:
            ent_type+=f'{i.capitalize()} '#type:ignore

        return [ent_data,ent_type]
    except TypeError:
        m.echo('No entity found.')
        return None


m.options.legacy_dict_return_values = True

target = ''

if len(sys.argv)>=2:
    target = sys.argv[1]
else:
    if entity()!=None:
        target='entity'
    else:
        target='block'

if target == 'block':
    blocks = block()

    if blocks!=None:
        m.echo(f'Block at: {blocks[0]}\nType: {blocks[1]}')

elif target=='entity':
    if len(sys.argv)<=2:
        ent_data = m.player_get_targeted_entity(100)
        d_position = ent_data['position']
        position = []
        for i in d_position:
            position.append(int(i))

        d_type:str = ent_data['type'].strip('entity.')
        d_type = d_type.split('.')[1]
        d_type = d_type.split('_')
        ent_type = ''
        for i in d_type:
            ent_type+=f'{i.capitalize()} '

        m.echo(f'Entity Name: {ent_data['name']}\nPosition: {position[0]} {position[1]} {position[2]}\nType: {ent_type}\nHealth: {ent_data['health']} ({round(ent_data['health']/1.5)} more fist crits)')
    elif len(sys.argv)==2 and sys.argv[2]=='nbt':
        m.echo(m.player_get_targeted_entity(100,nbt=True))
    else:
        m.echo(m.player_get_targeted_entity(100))

else:
    m.echo('Unknown Command')