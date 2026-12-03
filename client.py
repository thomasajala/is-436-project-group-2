import socket
import sys
import threading


def receive(client):
    # The first line is the welcome message. Each later line is a chat message.
    with client.makefile("r", encoding="utf-8") as incoming:
        for line in incoming:
            print("Server:", line, end="", flush=True)


def write(client):
    # Read the keyboard separately so replies can appear while you type.
    try:
        while True:
            message = input()
            if not message.strip():
                continue
            client.sendall((message + "\n").encode("utf-8"))
            if message.strip().lower() == "exit":
                break
    except (EOFError, OSError):
        pass

    # End the receive loop even if the server is waiting for keyboard input.
    try:
        client.shutdown(socket.SHUT_RDWR)
    except OSError:
        pass


if len(sys.argv) != 2:
    sys.exit("Usage: python client.py <port>")
try:
    port = int(sys.argv[1])
except ValueError:
    sys.exit("Port must be an integer.")
if not 1025 <= port <= 65535:
    sys.exit("Port must be between 1025 and 65535.")

try:
    with socket.create_connection(("localhost", port)) as client:
        write_thread = threading.Thread(target=write, args=(client,), daemon=True)
        write_thread.start()
        receive(client)
except OSError as error:
    sys.exit(f"Connection error: {error}")
except KeyboardInterrupt:
    pass
print("Chat closed.")