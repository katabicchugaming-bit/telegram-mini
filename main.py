from flask import Flask, send_file
import os

app = Flask(__name__)

BOT_TOKEN = "8054420371:AAFGP2gZor86NXgdmpvWpUEqd9fruRFQvpU"
ZONE_ID = "7333662"

@app.route('/')
def index():
    return send_file("index.html")

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
