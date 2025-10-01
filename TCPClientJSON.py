from socket import *
import threading
import json

#region JSON Methods
def ConvertInputToJSON(sentence):
    parts  = sentence.split()
    if len(parts ) != 3:
        print("Invalid input. Format: command number1 number2")
        return
    command = parts[0].upper()
    try:
        num1 = int(parts[1])
        num2 = int(parts[2])
    except Exception:
        print("Numbers must be integers")
        return

    # Make the parts into a JSON object
    sentenceJSON = {
        "command": command,
        "args": [num1, num2]
    }

    return sentenceJSON
#endregion

#region Message Methods
def ReceiveMessagesLoop(clientSocket):
    while(True):
        try:
            data = clientSocket.recv(1024)
            if (not data):
                print("Server closed the connection.")
                break
            sentence = data.decode("utf-8").strip()
            if (sentence): #Only print messages that are not empty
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
        sentence = input("Enter command followed by two numbers: ")
        if (not sentence):
            continue
        if (sentence.lower() == "quit"):
            break
        sentenceJSON = ConvertInputToJSON(sentence)
        if (sentenceJSON):
            SendMessage(json.dumps(sentenceJSON))
except KeyboardInterrupt:
    pass
finally:
    clientSocket.close()
    print("Disconnected.")