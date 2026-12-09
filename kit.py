import m
import sys
from msf import row_wise_give

kind = sys.argv[1]


if kind=='wemmbu' or kind=='w':
    m.echo('Giving Wemmbu kit...')
else:
    m.echo('\n\n\n\n\nGiving Base Elytra-Mace Kit')
    
m.execute("give @s mace[minecraft:enchantments={breach:4,wind_burst:2,unbreaking:3,mending:1},minecraft:custom_name='𝚁𝚎𝚊𝚙𝚎𝚛 𝚘𝚏 𝚂𝚘𝚞𝚕𝚜']")
m.execute('give @s firework_rocket 64')
m.execute('give @s elytra[minecraft:enchantments={unbreaking:3,mending:1}]')

#Amrmour and extras
m.execute(r'\give armour $ $')

#Rest of kit

m.execute("give @s totem_of_undying[minecraft:enchantments={protection:10},item_name='Totem Of Null']")
m.execute('give @s golden_apple 64')
m.execute("give @s netherite_sword[minecraft:unbreakable={},minecraft:enchantments={sharpness:5,fire_aspect:2,looting:3,unbreaking:3,mending:1},minecraft:custom_name='Null']")
m.execute('give @s ender_pearl 16')
m.execute("give @s wind_charge 64")
m.execute("give @s netherite_axe[minecraft:enchantments={efficiency:5,sharpness:5,fire_aspect:2,unbreaking:3,mending:1},minecraft:custom_name='Void']")

#Orbitals

if kind=='wemmbu' or kind=='w':
    for i in range(18):
        m.execute('/function orbital:give/stab_aim_3')
    for i in range(9):
        m.execute('/function orbital:give/nuke_aim_3')
else:
    items_per_row = {
        'totem_of_undying':1,
        'firework_rocket':192,
        'golden_apple':64,
        'experience_bottle':64,
        'ender_pearl':16,
        'wind_charge':128
    }
    row_wise_give(items_per_row)

m.echo('\n\nKit Given.\n\n\n\n\n\n\n')