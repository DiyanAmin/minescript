import socket
import sys
c = socket.socket()
c.connect(("127.0.0.1", int(sys.argv[1])))
c.send(sys.argv[2].encode())