from flask import Flask, request
import socket

app = Flask(__name__)

@app.route("/")
def home():
    # Get Visitor IP
    visitor_ip = request.headers.get("X-Forwarded-For",request.remote_addr)
    if ',' in visitor_ip:
        visitor_ip=visitor_ip.split(',')[0]

    # Optional: Get Server IP
    hostname = socket.gethostname()
    server_ip = socket.gethostbyname(hostname)

    # Device detection
    ua = request.headers.get("User-Agent", "")

    if "Mobile" in ua or "Android" in ua or "iPhone" in ua:
        device = "Mobile"
    elif "Windows" in ua or "MAC" in ua or "Linux" in ua:
        device = "Laptop"
    else:
        device = "PC"

    return f"Visitor IP: {visitor_ip} | Server IP: {server_ip} | Device: {device}"

if __name__ == "__main__":
    app.run(debug=True)
