from flask import Flask, request
import socket

app = Flask(__name__)

@app.route("/")
def home():
    
    
   # Get Server IP
    hostname = socket.gethostname()
    visitor_ip = socket.gethostbyname(hostname)

    # Device detection
    ua = request.headers.get("User-Agent", "")

    if "Mobile" in ua or "Android" in ua or "iPhone" in ua:
        device = "Mobile"
    elif "Windows" in ua or "MAC" in ua or "Linux" in ua:
        device = "Laptop"
    else:
        device = "PC"

    return f"Visitor IP: {visitor_ip} | Device: {device}"

if __name__ == "__main__":
    app.run(debug=True)
