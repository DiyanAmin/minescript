import m
import customtkinter as ctk
m.options.legacy_dict_return_values = True

#-----Functions-----

#Update Functions
def update_ep():
    try:
        entity_data = m.player_get_targeted_entity(1000)
        try:
            weapon_held = m.player_hand_items()['main_hand']['item']
        except KeyError:
            weapon_held = 'fists'

        materials = ['copper','diamond','iron','stone','netherite','golden','wooden']
        weapons = ['axe','sword','spear']
        damages = {
            'axe':[9,9,9,9,10,7,7],
            'spear':[2,4,3,2,5,1,1],
            'sword':[5,7,6,5,8,4,4]
            }

        valid_weapons = []
        for i in materials:
            for j in weapons:
                valid_weapons.append(f"minecraft:{i}_{j}")

        if weapon_held in valid_weapons:
            weapon_held = weapon_held.removeprefix('minecraft:').split('_')
            material = weapon_held[0]
            wtype = weapon_held[1]

            val = 0
            material2 = ''
            while material2!=material:
                material2 = materials[val]
                if material2==material:
                    break
                else:
                    val+=1
            
            dmg = round((entity_data['health']/2)/damages[wtype][val],2)

        else:
            dmg = .5

        ent_text = f"Type: {entity_data['type'].removeprefix('entity.minecraft.').capitalize()}\nAt: {int(entity_data['position'][0])} {int(entity_data['position'][1])} {int(entity_data['position'][2])}\nHealth: {entity_data['health']/2}\nHits: {round((entity_data['health']/2)/dmg,2)}\nCrits: {round(((entity_data['health']/2)/(dmg*1.5)),2)}"

    except (TypeError,ZeroDivisionError):
        ent_text='-'
    if ep.winfo_exists():
        ep_text.configure(text=ent_text)
        ep.after(100,update_ep)

#Window Creation Functions
def make_ep():
    global ep,ep_text
    do = bool(ep_tgl.get())
    if do:
        ep = ctk.CTkToplevel()
        ep.title('Entity Panel')
        ep.geometry('300x300')

        ep_text = ctk.CTkLabel(ep,text='-',text_color="#ff9500")

        ep_text.pack()

        update_ep()
    else:
        ep.destroy()

#Window
cp = ctk.CTk()
cp.title('Hacks Hub')
cp.geometry('400x400')

#Widgets
ep_tgl = ctk.CTkSwitch(cp,text='Entity Panel',onvalue=True,offvalue=False,command=make_ep)

ep_tgl.pack()
ep_tgl.deselect()

cp.mainloop()