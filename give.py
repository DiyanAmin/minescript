import m
import sys
from random import choice,randint
from keyboard import is_pressed as ip
from time import sleep
m.options.legacy_dict_return_values=True
item = sys.argv[1]

god = False

if item=='armour':
    if not god:
        if len(sys.argv)==3:
            m.execute('/item replace entity @a armor.chest with minecraft:netherite_chestplate[minecraft:enchantments={protection:4,unbreaking:3,mending:1}]')
            m.execute('/item replace entity @a armor.legs with minecraft:netherite_leggings[minecraft:enchantments={protection:4,swift_sneak:3,unbreaking:3,mending:1}]')
            m.execute('/item replace entity @a armor.feet with minecraft:netherite_boots[minecraft:enchantments={protection:4,feather_falling:4,unbreaking:3,mending:1}]')
            m.execute('/item replace entity @a armor.head with minecraft:netherite_helmet[minecraft:enchantments={protection:4,unbreaking:3,mending:1}]')
            m.execute('/item replace entity @a weapon.offhand with minecraft:totem_of_undying[minecraft:enchantments={protection:10}]')
            sleep(0.1)
            m.execute(r'\give armour $ $')
        
        elif len(sys.argv)==3:
            m.execute('/item replace entity '+{sys.argv[2]}+' armor.chest with minecraft:netherite_chestplate[minecraft:enchantments={protection:4,unbreaking:3,mending:1}]')
            m.execute('/item replace entity '+{sys.argv[2]}+' armor.legs with minecraft:netherite_leggings[minecraft:enchantments={protection:4,swift_sneak:3,unbreaking:3,mending:1}]')
            m.execute('/item replace entity '+{sys.argv[2]}+' armor.feet with minecraft:netherite_boots[minecraft:enchantments={protection:4,feather_falling:4,unbreaking:3,mending:1}]')
            m.execute('/item replace entity '+{sys.argv[2]}+' armor.head with minecraft:netherite_helmet[minecraft:enchantments={protection:4,unbreaking:3,mending:1}]')
            m.execute('/item replace entity '+{sys.argv[2]}+' weapon.offhand with minecraft:totem_of_undying[minecraft:enchantments={protection:10}]')

        elif len(sys.argv)==4:
            if sys.argv[2]=='Emperor':
                material=r"redstone},item_name='Armour Piece of Hades, Emperor of Elysium']"
            elif sys.argv[2]=='purifier':
                material=r'quartz}]'
            elif sys.argv[2]=='$':
                material = str(choice(['redstone','quartz']))+r'}]'
            elif sys.argv[2]=='schizophrenia':
                while not ip('x'):
                    material = str(choice(['redstone','quartz']))+r'}]'
                    interval = randint(1,10)
                    inv = m.player_inventory()
                    replace=True
                    for i in inv:
                        if i['item']=='minecraft:elytra' and i['slot']==38:
                            replace=False
                    if replace:
                        m.execute('/item replace entity @s armor.head with minecraft:netherite_helmet['+r'minecraft:enchantments={protection:4,unbreaking:3,mending:1},trim={pattern:flow,material:'+material)
                        m.execute('/item replace entity @s armor.legs with minecraft:netherite_leggings['+r'minecraft:enchantments={protection:4,swift_sneak:3,unbreaking:3,mending:1},trim={pattern:silence,material:'+material)
                        m.execute('/item replace entity @s armor.feet with minecraft:netherite_boots['+r'minecraft:enchantments={protection:4,feather_falling:4,unbreaking:3,mending:1},trim={pattern:raiser,material:'+material)
                        m.execute('/item replace entity @s armor.chest with minecraft:netherite_chestplate['+r'minecraft:enchantments={protection:4,unbreaking:3,mending:1},trim={pattern:raiser,material:'+material)
                        m.execute('/item replace entity @s weapon.offhand with minecraft:totem_of_undying['+r'minecraft:enchantments={protection:10}]')
                    m.echo(replace) 
                    sleep(10)
                m.echo('Done.')

            m.execute('/item replace entity @s armor.head with minecraft:netherite_helmet['+r'minecraft:enchantments={protection:4,unbreaking:3,mending:1},trim={pattern:flow,material:'+material)
            m.execute('/item replace entity @s armor.legs with minecraft:netherite_leggings['+r'minecraft:enchantments={protection:4,swift_sneak:3,unbreaking:3,mending:1},trim={pattern:silence,material:'+material)
            m.execute('/item replace entity @s armor.feet with minecraft:netherite_boots['+r'minecraft:enchantments={protection:4,feather_falling:4,unbreaking:3,mending:1},trim={pattern:raiser,material:'+material)
            m.execute('/item replace entity @s armor.chest with minecraft:netherite_chestplate['+r'minecraft:enchantments={protection:4,unbreaking:3,mending:1},trim={pattern:raiser,material:'+material)
            m.execute('/item replace entity @s weapon.offhand with minecraft:totem_of_undying['+r'minecraft:enchantments={protection:10,unbreaking:3,mending:1}]')
    else:
        if len(sys.argv)==3:
            m.execute('/item replace entity @a armor.chest with minecraft:netherite_chestplate[minecraft:unbreakable={},minecraft:enchantments={protection:5,unbreaking:3,mending:1}]')
            m.execute('/item replace entity @a armor.legs with minecraft:netherite_leggings[minecraft:unbreakable={},minecraft:enchantments={protection:5,swift_sneak:3,unbreaking:3,mending:1}]')
            m.execute('/item replace entity @a armor.feet with minecraft:netherite_boots[minecraft:unbreakable={},minecraft:enchantments={protection:5,feather_falling:4,unbreaking:3,mending:1}]')
            m.execute('/item replace entity @a armor.head with minecraft:netherite_helmet[minecraft:unbreakable={},minecraft:enchantments={protection:5,unbreaking:3,mending:1}]')
            m.execute('/item replace entity @a weapon.offhand with minecraft:totem_of_undying[minecraft:enchantments={protection:10}]')
            sleep(0.1)
            m.execute(r'\give armour $ $')
        
        elif len(sys.argv)==3:
            m.execute('/item replace entity '+{sys.argv[2]}+' armor.chest with minecraft:netherite_chestplate[minecraft:unbreakable={},minecraft:enchantments={protection:5,unbreaking:3,mending:1}]')
            m.execute('/item replace entity '+{sys.argv[2]}+' armor.legs with minecraft:netherite_leggings[minecraft:unbreakable={},minecraft:enchantments={protection:5,swift_sneak:3,unbreaking:3,mending:1}]')
            m.execute('/item replace entity '+{sys.argv[2]}+' armor.feet with minecraft:netherite_boots[minecraft:unbreakable={},minecraft:enchantments={protection:5,feather_falling:4,unbreaking:3,mending:1}]')
            m.execute('/item replace entity '+{sys.argv[2]}+' armor.head with minecraft:netherite_helmet[minecraft:unbreakable={},minecraft:enchantments={protection:5,unbreaking:3,mending:1}]')
            m.execute('/item replace entity '+{sys.argv[2]}+' weapon.offhand with minecraft:totem_of_undying[minecraft:unbreakable={},minecraft:enchantments={protection:10}]')

        elif len(sys.argv)==4:
            if sys.argv[2]=='Emperor':
                material=r"redstone},item_name='Armour Piece of Hades, Emperor of Elysium']"
            elif sys.argv[2]=='purifier':
                material=r'quartz}]'
            elif sys.argv[2]=='$':
                material = str(choice(['redstone','quartz']))+r'}]'
            elif sys.argv[2]=='schizophrenia':
                while not ip('x'):
                    material = str(choice(['redstone','quartz']))+r'}]'
                    interval = randint(1,10)
                    inv = m.player_inventory()
                    replace=True
                    for i in inv:
                        if i['item']=='minecraft:elytra' and i['slot']==38:
                            replace=False
                    if replace:
                        m.execute('/item replace entity @s armor.head with minecraft:netherite_helmet['+r'minecraft:enchantments={protection:4,unbreaking:3,mending:1},trim={pattern:flow,material:'+material)
                        m.execute('/item replace entity @s armor.legs with minecraft:netherite_leggings['+r'minecraft:enchantments={protection:4,swift_sneak:3,unbreaking:3,mending:1},trim={pattern:silence,material:'+material)
                        m.execute('/item replace entity @s armor.feet with minecraft:netherite_boots['+r'minecraft:enchantments={protection:4,feather_falling:4,unbreaking:3,mending:1},trim={pattern:raiser,material:'+material)
                        m.execute('/item replace entity @s armor.chest with minecraft:netherite_chestplate['+r'minecraft:enchantments={protection:4,unbreaking:3,mending:1},trim={pattern:raiser,material:'+material)
                        m.execute('/item replace entity @s weapon.offhand with minecraft:totem_of_undying['+r'minecraft:enchantments={protection:10}]')
                    m.echo(replace) 
                    sleep(10)
                m.echo('Done.')

            m.execute('/item replace entity @s armor.head with minecraft:netherite_helmet['+r'minecraft:enchantments={protection:4,unbreaking:3,mending:1},trim={pattern:flow,material:'+material)
            m.execute('/item replace entity @s armor.legs with minecraft:netherite_leggings['+r'minecraft:enchantments={protection:4,swift_sneak:3,unbreaking:3,mending:1},trim={pattern:silence,material:'+material)
            m.execute('/item replace entity @s armor.feet with minecraft:netherite_boots['+r'minecraft:enchantments={protection:4,feather_falling:4,unbreaking:3,mending:1},trim={pattern:raiser,material:'+material)
            m.execute('/item replace entity @s armor.chest with minecraft:netherite_chestplate['+r'minecraft:enchantments={protection:4,unbreaking:3,mending:1},trim={pattern:raiser,material:'+material)
            m.execute('/item replace entity @s weapon.offhand with minecraft:totem_of_undying['+r'minecraft:enchantments={protection:10,unbreaking:3,mending:1}]')

elif item=='e':
    m.execute(r'/give @s elytra[minecraft:enchantments={unbreaking:3,mending:1}]')

elif item=='kb':
    if len(sys.argv)==3:
        sub_item = sys.argv[2]
    else:
        sub_item='stick'
    
    enchants = r'{knockback:244}'
    m.execute(f"give @s {sub_item}[minecraft:enchantments={enchants},minecraft:custom_name='Flinger']")

elif item=='osc':
    if len(sys.argv)==2:
        m.execute("give @s fishing_rod[minecraft:item_name='Orbital Strike Canon Mk.1']")
    elif len(sys.argv)==3:
        m.execute(f"give @s fishing_rod[minecraft:item_name='Orbital Strike Canon Mk.1'] {sys.argv[2]}")
    else:
        m.echo('Usage: give osc <optional amount>')

elif item=='mob':
    if len(sys.argv)==2:
        m.echo('Usage: give mob <mob name> <optional mob amount> <optional rod amount>')
    else:
        mob = sys.argv[2]
        if len(sys.argv)==4:
            mob_amt=int(sys.argv[3])
        else:
            mob_amt=10

        if len(sys.argv)==4:
            amt=int(sys.argv[4])
        else:
            amt=1

        m.execute(f"give @s fishing_rod[minecraft:item_name='{mob} Orbital'] {amt}")

        m.msf.write_json({"username": "Hades18369", "bridging_cords": [-120, -22, 178],"Mob Orbital":{"mob":mob,"amount":mob_amt}},-1)

elif item=='warden':
    m.execute('/give @s minecraft:waxed_lightning_rod[minecraft:item_name={"text":"⚡ Warden Rod ⚡","color":"dark_aqua","italic":false}]')
    m.execute('\\listen rod')

else:
    m.execute(f'/give @s {item}')