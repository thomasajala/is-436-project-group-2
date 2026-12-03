import socket
import sys
import threading


def get_valid_port():
    """Read and validate the TCP port from command-line arguments."""
    if len(sys.argv) != 2:
        print("Usage: python server.py <port>")
        sys.exit(1)

    try:
        port = int(sys.argv[1])
    except ValueError:
        print("Error: Port must be an integer.")
        sys.exit(1)

    # Core requirement: port must be between 1025 and 65535
    if not (1025 <= port <= 65535):
        print("Error: Port must be between 1025 and 65535.")
        sys.exit(1)

    return port


def receive_messages(client_socket, stop_event):
    """Continuously listen for incoming messages from the connected client."""
    while not stop_event.is_set():
        try:
            data = client_socket.recv(1024)
            if not data:
                print("\nDisconnected.")
                stop_event.set()
                break

            message = data.decode("utf-8").strip()
            if message.lower() == "exit":
                print("\nClient has left the chat.")
                stop_event.set()
                break

            print(f"\nClient: {message}")
            print("Server: ", end="", flush=True)
        except OSError:
            # Socket was closed during shutdown
            break


def main():
    port = get_valid_port()
    host = "0.0.0.0"  # Listen on all available network interfaces

    # Create a TCP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    client_socket = None
    stop_event = threading.Event()

    try:
        server_socket.bind((host, port))
        server_socket.listen(1)  # Accept 1 client connection
        print(f"Server listening on port {port}. Waiting for a client...")

        client_socket, client_addr = server_socket.accept()
        print(f"Connected to client at {client_addr}")

        # Send welcome message upon connection
        welcome_msg = (
            "Welcome to the Cruise Ship Chat Server! "
            "Type 'exit' at any time to disconnect.\n"
        )
        client_socket.sendall(welcome_msg.encode("utf-8"))

        # Start background thread to receive messages while server user types
        recv_thread = threading.Thread(
            target=receive_messages,
            args=(client_socket, stop_event),
            daemon=True,
        )
        recv_thread.start()

        # Main loop for sending messages from the server console
        while not stop_event.is_set():
            msg = input("Server: ")
            if stop_event.is_set():
                break

            if msg.strip().lower() == "exit":
                client_socket.sendall("Server is shutting down\n".encode("utf-8"))
                stop_event.set()
                break

            client_socket.sendall((msg + "\n").encode("utf-8"))

    except KeyboardInterrupt:
        print("\nShutting down server")
    except OSError as e:
        print(f"Socket error: {e}")
    finally:
        # Graceful shutdown: ensure all sockets are closed
        stop_event.set()
        if client_socket:
            client_socket.close()
        server_socket.close()
        print("Server is closed")


if __name__ == "__main__":
    main()

