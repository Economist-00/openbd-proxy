from flask import Flask, request, Response
import requests
import os

app = Flask(__name__)

OPENBD_URL = "https://api.openbd.jp/v1/get"
API_KEY = os.getenv("PROXY_KEY")  # optional shared secret

@app.get("/openbd")
def openbd():
    # (optional) simple auth so strangers can’t use your proxy
    if API_KEY and request.headers.get("X-Proxy-Key") != API_KEY:
        return {"error": "unauthorized"}, 401

    isbn = request.args.get("isbn", "").strip()
    if not isbn:
        return {"error": "missing isbn"}, 400

    r = requests.get(
        OPENBD_URL,
        params={"isbn": isbn},
        timeout=10,
        headers={"User-Agent": "openbd-proxy/1.0"},
    )
    # Pass through response exactly as JSON
    return Response(r.content, status=r.status_code, content_type="application/json; charset=utf-8")
