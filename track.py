import json,time,m,sys,math
from keyboard import is_pressed
from time import sleep
import customtkinter as ctk
m.msf.add_job()
m.options.legacy_dict_return_values = True
entity = sys.argv[1]
ent_num = 1

if len(sys.argv)>2:
    ent_num=len(sys.argv)

entities=m.entities()

names = {h['name']: h['position'] for h in entities}

def distance(pos1, pos2):
    return math.sqrt(
        (pos1[0] - pos2[0])**2 +
        (pos1[1] - pos2[1])**2 +
        (pos1[2] - pos2[2])**2
    )

def upd_webpage():
    while not is_pressed('t'):
        player_pos = m.player_position()

        entities = m.entities()
        names = {
            h['name']: (h['position'], h['type'])
            for h in entities
        }

        data = {}

        for name, (pos, etype) in names.items():

            if etype != "entity.minecraft.player":
                continue

            if name == m.player_name():
                continue

            data[name] = {
                "player_pos": [
                    round(pos[0], 1),
                    round(pos[1], 1),
                    round(pos[2], 1)
                ],
                "distance": round(
                    distance(pos, player_pos),
                    1
                )
            }

        with open("hud.json", "w") as f:
            json.dump(data, f, indent=4)

        sleep(0.1)

if entity == "near":
    while not is_pressed('t'):
        def upd():
            entities = m.entities()
            names = {h['name']: (h['position'], h['type']) for h in entities}

            player_pos = m.player_position()  # [x, y, z]

            global nearby
            nearby = []
            for name, (cords, etype) in names.items():
                if etype == "entity.minecraft.player" and name!=m.player_name() : 
                    if distance(cords, player_pos) <= 50:
                        x, y, z = cords
                        dist = round(distance(cords, player_pos), 1)
                        nearby.append(f"{name} [{dist} blocks]")

            if r.winfo_exists():
                players = ''
                players_appended = 0
                if nearby:
                    for i in nearby:
                        players+=f'{i}\n'
                        players_appended+=1
                        if players_appended==8:
                            players+=f'+{len(nearby)-8} more'
                            break
                else:
                    players = 'No players found.'
                lblplayers.configure(text=players)
                r.after(100,upd)
            else:
                return

        global nearby
        r = ctk.CTk()
        r.geometry('300x300+0+410')
        r.overrideredirect(True)
        r.attributes('-topmost',True)
        r.title('Nearby Players')
        r.attributes(transparentcolor='#ffffff')
        r.config(bg='#ffffff')

        lblplayers = ctk.CTkLabel(r,text='-',text_color="#dd0505",bg_color='#ffffff',font=('Helvetica',26))

        lblplayers.pack(pady=10)
        upd()
        r.mainloop()
            
        if is_pressed('t'):
            break

        sleep(0.5)

elif entity == 'info':
    upd_webpage()

if ent_num>2:
    if sys.argv[2]!='look':
        tracking = []
        for i in sys.argv:
            tracking.append(i)
        tracking.pop(0)
        val = 1
        while not is_pressed('t'):
            for k in tracking:
                m.echo(f'{k} is at {names[k]} [{val}]\n')
            sleep(0.5)
            val+=1
    elif sys.argv[2]=='look':
        while not is_pressed('t'):
            try:
                m.echo(f'\n\n\n{entity} is at {names[entity]}\n\n\n')
                x,y,z = names[entity][0] , names[entity][1] , names[entity][2]
                m.player_look_at(x,(y+1),z)
                sleep(0.01)
            except KeyError:
                m.echo('Entity not found (404)')
                break

else:
    val=1
    while not is_pressed('t'):
        m.echo(f'\n\n\n{entity} is at {names[entity]} [{val}]\n\n\n\n')
        sleep(0.5)
        val+=1

m.msf.add_job(-1)