import socket
import subprocess
def check_connection():
    print("Network Connectivity Troubleshooting")
    print("----------------------------------")
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)

        print("Computer Name:", hostname)
        print("IP Address:", ip_address)

        result = subprocess.call(
            ["ping", "-n", "4", "8.8.8.8"]
        )

        if result == 0:
            print("\nInternet connectivity is working.")
        else:
            print("\nInternet connectivity failed.")

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    check_connection()
