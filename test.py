import m
m.options.legacy_dict_return_values = True

x,y,z = m.player_position()

m.echo(m.msf.generate_concentric_rings(x,z))