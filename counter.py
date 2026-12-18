import m
import socket
import sys
import threading
from time import sleep
from keyboard import is_pressed as ip
from diyanLib.utils import convert_to_perc
m.options.legacy_dict_return_values = True

try:port=int(sys.argv[1])
except (ValueError,IndexError):port=35001

def cobble_gen(request:str):
    pid = request[2]
    try:
        chunks = request.split('.')
    except IndexError:
        m.echo(f'Cobblegen {pid} broken.')
        return

    chunks.pop()
    chunks.pop(0)
    x,y,z = [float(i) for i in chunks]
    m.player_look_at(x+1,y,z)

def handle_client(client_socket):

    with client_socket as sock:
        request:str = sock.recv(1024).decode()
        if request.startswith('cg'):
            cobble_gen(request)

        else:
            m.echo(f'[{port}] Got: {request}')

        sock.send(b'GOT')

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(('127.0.0.1',port))
server.listen(5)

while not ip('t'):
    if ip('t'):
        break
    
    client,address = server.accept()
    client_handler = threading.Thread(target=handle_client,args=(client,))
    client_handler.start()
    sleep(0.1)