# Cruise Ship Chat

Cruise Ship Chat is a Python program that lets two people exchange
text messages over a TCP connection. One person types in the server
terminal, and the other types in the client terminal.

## Requirements

- Python 3. No additional packages are needed.
- Two terminals on the same computer. The client connects to `localhost`.

## How to run the chat

1. Open two terminals in the folder containing `server.py` and `client.py`.
2. In the first terminal, run `python server.py 5000`.
3. When the server says it is waiting for a client, run `python client.py 5000` in the second terminal.
4. Once the welcome message appears, type a message in either terminal and press Enter to send it.