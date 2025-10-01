from socket import *
import threading

#region Message Methods
def ReceiveMessagesLoop(clientSocket):
    while(True):
        try:
            sentence = clientSocket.recv(1024).decode("utf-8").strip()
            print(f"Received: {sentence}")
        except Exception:
            print("Connection lost.")
            break
    clientSocket.close()

def SendMessage(message):    
    clientSocket.send((message).encode("utf-8"))
    print(f'Sent: {message}')
#endregion

#region Main Loop
serverName = '127.0.0.1'
serverPort = 12000
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))
print('Connected to server.')

# Listen for messages
threading.Thread(target=ReceiveMessagesLoop, args=(clientSocket,)).start()

# Listen for keyboard inputs
try:
    while True:
        sentence = input("Enter command or numbers: ")
        if (not sentence):
            continue
        if (sentence.lower() == "quit"):
            break
        SendMessage(sentence)
except KeyboardInterrupt:
    pass
finally:
    clientSocket.close()
    print("Disconnected.")