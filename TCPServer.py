import socket
import threading
import random

#region Message Handler Methods
def Handle_Random(connectionSocket, args):
    if (len(args) != 2):
        SendMessage(connectionSocket, "Error: need two numbers")
        return
    try:
        a = int(args[0])
        b = int(args[1])
        if a >= b:
            SendMessage(connectionSocket, "Error: first number must be less than second")
            return
        else:
            SendMessage(connectionSocket, str(random.randrange(a, b+1)))
    except Exception:
        SendMessage(connectionSocket, "Error: arguments must be integers")

def Handle_Add(connectionSocket, args):
    if (len(args) != 2):
        SendMessage(connectionSocket, "Error: need two numbers")
        return
    try:
        a = int(args[0])
        b = int(args[1])
        SendMessage(connectionSocket, str(a + b))
    except Exception:
        SendMessage(connectionSocket, "Error: arguments must be integers")

def Handle_Subtract(connectionSocket, args):
    if (len(args) != 2):
        SendMessage(connectionSocket, "Error: need two numbers")
        return
    try:
        a = int(args[0])
        b = int(args[1])
        SendMessage(connectionSocket, str(a - b))
    except Exception:
        SendMessage(connectionSocket, "Error: arguments must be integers")

#endregion

#region Message Handler Dictionary
handlers = {
    "ADD": Handle_Add,
    "SUBTRACT": Handle_Subtract,
    "RANDOM": Handle_Random,
}
#endregion

#region Connection Methods
def ReceiveConnections(serverSocket):
    connectionSocket, addr = serverSocket.accept()
    print(f'Connection established with {addr}')
    return connectionSocket

def HandleConnection(connectionSocket):
    try:
        clientConnected = True
        current_command = None  
        
        while (clientConnected):
            sentence = ReceiveMessage(connectionSocket).strip().upper()

            # First message - command
            if (current_command is None):
                current_command = sentence
                if (current_command in handlers):
                    SendMessage(connectionSocket, "Input numbers")
                else:
                    SendMessage(connectionSocket, "Unknown command")
                    current_command = None
                continue

            # Second message - numbers
            args = sentence.split()
            handlers[current_command](connectionSocket, args)
            current_command = None # Reset
    except Exception:
        print("Error in HandleConnection. Client might have disconnected")
    finally:
        connectionSocket.close()
        print("Connection closed")
#endregion

#region Message Methods
def ReceiveMessage(connectionSocket):
    sentence = connectionSocket.recv(1024).decode("utf-8")
    print(f'Received message: {sentence}')
    return sentence

def SendMessage(connectionSocket, message):  
    connectionSocket.send((message + "\n").encode("utf-8"))
    print(f'Sent back: {message}')
#endregion

#region Main Loop
serverPort = 12000
maxWaitingClients = 1

serverSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(maxWaitingClients)
isRunning = True
print('The server is now ready to receive')

while (isRunning):
    connectionSocket = ReceiveConnections(serverSocket)
    threading.Thread(target=HandleConnection, args=(connectionSocket,)).start()
#endregion