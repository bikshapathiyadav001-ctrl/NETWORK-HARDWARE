
import socket

HOST = '0.0.0.0'
PORT = 5000

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)

        print("=" * 40)
        print(" SMALL OFFICE NETWORK SERVER")
        print("=" * 40)
        print("Server IP: 0.0.0.0")
        print("Port:", PORT)
        print("Server is running...")
        print("Waiting for client connection...\n")

        while True:
            client_socket, address = server_socket.accept()

            print("Client connected:", address)

            try:
                message = client_socket.recv(1024).decode('utf-8')

                if message:
                    print("Received:", message)

                    response = (
                        "Connection successful!\n"
                        "Server is active.\n"
                        "Network communication is working."
                    )

                    client_socket.sendall(response.encode('utf-8'))

            except Exception as error:
                print("Client communication error:", error)

            finally:
                client_socket.close()
                print("Client disconnected.\n")

    except KeyboardInterrupt:
        print("\nServer stopped by user.")

    except Exception as error:
        print("Server error:", error)

    finally:
        server_socket.close()
        print("Server closed.")

if __name__ == "__main__":
    start_server()


