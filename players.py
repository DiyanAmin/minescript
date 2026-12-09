import m
import sys
m.options.legacy_dict_return_values = True

players = m.get_players()
ent_data = {}
names = []
cords = []

val = 0
while val!=len(players):
    ent_data[players[val]['name']] = players[val]['position']
    val+=1

ent_data.pop('Hades18369')
players_file_data = ''
for i in ent_data:
    players_file_data+=(i+',')

if len(sys.argv) == 2:
    if sys.argv[1]=='refresh':
        players = m.get_players()
        ent_data = {}
        names = []
        cords = []

        val = 0
        while val!=len(players):
            ent_data[players[val]['name']] = players[val]['position']
            val+=1

        ent_data.pop('Hades18369')
        players_file_data = ''
        for i in ent_data:
            players_file_data+=(i+',')

        with open('players.txt','w') as f:
            f.write(players_file_data)
        
        m.echo('Refreshed Player List')

if len(sys.argv)==1:
    player_no = 1
    for e in ent_data:
        x,y,z = ent_data[e]
        m.echo(f'{player_no}. {e} is at {int(x)} {int(y)} {int(z)}\n')
        player_no+=1
    m.echo('Done')
elif len(sys.argv)==2:
    for e in ent_data:
        if e==sys.argv[1]:
            m.echo(f'{e} is at {ent_data[e]}')
elif len(sys.argv)==3:
    if sys.argv[2]!='kill':
        for e in ent_data:
            if e==sys.argv[1]:
                m.echo(f'{e} is at {ent_data[e]}')
                m.execute(f'/tp @s {ent_data[e][0]} {ent_data[e][1]} {ent_data[e][2]}')
                break
    elif sys.argv[2]=='kill':
        for e in ent_data:
            m.execute(f'/kill {e}')