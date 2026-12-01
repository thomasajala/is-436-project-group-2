import socket
import sys
import threading


def send_messages(connection):
    try:
        while True:
            message = input()
            connection.sendall((message + "\n").encode("utf-8"))
            if message.strip().lower() == "exit":
                break
    except (EOFError, OSError):
        pass
    finally:
        try:
            connection.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python client.py <port>")
    try:
        port = int(sys.argv[1])
    except ValueError:
        sys.exit("Port must be an integer.")
    if not 1025 <= port <= 65535:
        sys.exit("Port must be between 1025 and 65535.")

    try:
        with socket.create_connection(("localhost", port)) as connection:
            with connection.makefile("r", encoding="utf-8") as incoming:
                welcome = incoming.readline()
                if not welcome:
                    sys.exit("Server disconnected before sending a welcome message.")
                print(welcome.rstrip("\n"), flush=True)
                threading.Thread(target=send_messages, args=(connection,), daemon=True).start()
                for message in incoming:
                    print("Server:", message.rstrip("\n"), flush=True)
    except OSError as error:
        sys.exit(f"Connection error: {error}")
    except KeyboardInterrupt:
        pass
    print("Chat closed.")


if __name__ == "__main__":
    main()
