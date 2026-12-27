from flask import Flask, render_template, request, jsonify, session
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
import os
import re
import unicodedata

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-before-public-use")
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)

# Replace these sample riddles and accepted answers with your own.
RIDDLES = [
    {
        "level": "NORMAL",
        "question": "যত কাটবে, তত বড় হবে—সেটা কী?",
        "answers": ["গর্ত", "hole"],
        "hint": "মাটির কথা ভাবো।",
    },
    {
        "level": "MEDIUM",
        "question": "যার দাঁত আছে, কিন্তু সে কখনো কামড়াতে পারে না—সেটা কী?",
        "answers": ["চিরুনি", "comb"],
        "hint": "চুলের সঙ্গে এর সম্পর্ক আছে।",
    },
    {
        "level": "HARD",
        "question": "অন্যকে শুকাতে গিয়ে নিজে ভিজে যায়—সেটা কী?",
        "answers": ["তোয়ালে", "তোয়ালে", "গামছা", "towel"],
        "hint": "গোসলের পর কাজে লাগে।",
    },
]

def now_text():
    return datetime.now(ZoneInfo("Asia/Dhaka")).strftime("%Y-%m-%d %H:%M:%S %Z")

def visitor_ip():
    # Cloudflare Tunnel supplies CF-Connecting-IP. For local testing, use remote_addr.
    # Do not trust arbitrary forwarded headers if you expose Flask directly to the internet.
    return request.headers.get("CF-Connecting-IP") or request.remote_addr or "unknown"

def normalize_answer(value):
    value = unicodedata.normalize("NFKC", str(value or "")).strip().casefold()
    value = re.sub(r"\s+", "", value)
    return value

@app.get("/")
def home():
    session.setdefault("level", 0)
    return render_template("index.html", total=len(RIDDLES))

@app.post("/api/visit")
def log_visit():
    data = request.get_json(silent=True) or {}
    stamp = now_text()
    ip = visitor_ip()

    browser_fields = [
        ("Time", stamp),
        ("User-Agent", request.headers.get("User-Agent", "unknown")),
        ("Browser", data.get("browser", "not reported")),
        ("Platform", data.get("platform", "not reported")),
        ("Language", data.get("language", "not reported")),
        ("Timezone", data.get("timezone", "not reported")),
        ("Screen", data.get("screen", "not reported")),
        ("CPU cores", data.get("cpuCores", "not available")),
        ("Device memory (GB)", data.get("deviceMemory", "not available")),
        ("", ""),
    ]
    with (LOG_DIR / "browser_info.txt").open("a", encoding="utf-8") as f:
        f.write("\n".join(f"{k}: {v}" if k else "" for k, v in browser_fields) + "\n")

    with (LOG_DIR / "ip_info.txt").open("a", encoding="utf-8") as f:
        f.write(f"Time: {stamp}\nIP: {ip}\n\n")

    return jsonify({"ok": True})

@app.post("/api/location")
def receive_location():
    data = request.get_json(silent=True) or {}
    try:
        lat = float(data["latitude"])
        lon = float(data["longitude"])
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError("out of range")
    except (KeyError, TypeError, ValueError):
        return jsonify({"ok": False, "error": "Invalid coordinates"}), 400

    maps_url = f"https://www.google.com/maps?q={lat:.6f},{lon:.6f}"
    print("\n" + "=" * 54, flush=True)
    print("📍 VISITOR SHARED LOCATION (with browser permission)", flush=True)
    print(f"Latitude : {lat:.6f}", flush=True)
    print(f"Longitude: {lon:.6f}", flush=True)
    print(f"Google Maps: {maps_url}", flush=True)
    print("=" * 54 + "\n", flush=True)
    return jsonify({"ok": True, "mapsUrl": maps_url})

@app.post("/api/verify")
def verify():
    data = request.get_json(silent=True) or {}
    try:
        level = int(data.get("level", -1))
    except (TypeError, ValueError):
        return jsonify({"ok": False, "message": "Invalid level."}), 400

    current = int(session.get("level", 0))
    if level != current or not (0 <= level < len(RIDDLES)):
        return jsonify({"ok": False, "message": "আগের ধাপটি সম্পন্ন করো।"}), 400

    answer = normalize_answer(data.get("answer", ""))
    accepted = {normalize_answer(a) for a in RIDDLES[level]["answers"]}

    if answer in accepted:
        session["level"] = min(current + 1, len(RIDDLES))
        complete = session["level"] == len(RIDDLES)
        return jsonify({
            "ok": True,
            "complete": complete,
            "nextLevel": session["level"],
            "message": "সঠিক উত্তর! পরের Level আনলক হয়েছে।" if not complete else "অভিনন্দন! তুমি সব Challenge সম্পন্ন করেছ!",
        })

    return jsonify({"ok": False, "message": "উত্তরটি সঠিক হয়নি। আবার চেষ্টা করো।"})

@app.get("/api/state")
def state():
    current = min(int(session.get("level", 0)), len(RIDDLES) - 1)
    complete = int(session.get("level", 0)) >= len(RIDDLES)
    return jsonify({
        "level": current,
        "complete": complete,
        "riddle": None if complete else {
            "level": RIDDLES[current]["level"],
            "question": RIDDLES[current]["question"],
            "hint": RIDDLES[current]["hint"],
        },
        "progress": int(session.get("level", 0)),
        "total": len(RIDDLES),
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
