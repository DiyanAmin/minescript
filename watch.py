import m
import sys
from time import sleep
from keyboard import is_pressed as ip
m.options.legacy_dict_return_values = True

try:
    x,y,z = m.player_get_targeted_block(10000).position
except IndexError:
    x,y,z = m.player_position();y-=1

org_block = m.getblock(x,y,z)
cg = False
if len(sys.argv)==3:
    if sys.argv[1]=='cg':
        cg = True
        pid = int(sys.argv[2])
        m.echo(f'Watching cobblestone generator {pid}.')
else:
    m.echo(f'Watching block {org_block.strip('minecraft:')}')

while not ip('t'):
    block = m.getblock(x,y,z)
    if block=='minecraft:air':
        m.execute(f"\\sendmsg 35001 'cg{pid}.{x}.{y}.{z}.broke'")

    if cg:
        sleep(2)
    else:
        sleep(0.1)