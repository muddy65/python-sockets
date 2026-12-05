import socket
import sys  #interpret commandlin

#create a socket
def create_soocket():
    try:
        global host
        global port 
        global s 

        host = ""
        port = 1000

        s = socket.socket()

    except socket.error as e:
        print("Socket creation error: "+ str(e))

# Binding a port and listening for connection

def bind_socket():
    try:
        global host
        global port
        global s

        print("Binding the port "+ str(port))
        s.bind((host, port))
        s.listen(5)

    except socket.error as err:
        print("socket binding error "+str(err) + "\n" + "Retrying...")
        bind_socket()

#Establish connecion with the client and the socket must be listening
def socket_accept():
    conn, address = s.accept()
    print("Connection has been established: " +  "IP" + address[0] + "PORT " + str(address[1]))
    send_commands(conn)
    conn.close()

#Send commands to client 
def send_commands(conn):
    while True:
        cmd = input()
        if cmd == "quit":
            conn.close()
            s.close()
            sys.exit()

        if len(str.encode(cmd)) > 0 :
            conn.send(str.encode(cmd))
            client_response = str(conn.recv(1024), "utf-8")
            print(client_response, end = "")

def main():
    create_soocket()
    bind_socket()
    socket_accept()

main()



