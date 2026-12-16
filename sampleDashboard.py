from flask import Flask, request, jsonify, render_template_string
from datetime import datetime
import threading

app = Flask(__name__)

# Store received payloads
messages = []
lock = threading.Lock()

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Classroom POST Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            margin: 0;
            padding: 30px;
        }

        h1 {
            color: #1e293b;
            margin-bottom: 5px;
        }

        .subtitle {
            color: #64748b;
            margin-bottom: 25px;
        }

        .cards {
            display: grid;
            grid-template-columns: repeat(
                auto-fill, minmax(280px, 1fr)
            );
            gap: 20px;
        }

        .card {
            background: white;
            border-radius: 12px;
            padding: 20px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.08);
            border-top: 5px solid #2563eb;
        }

        .card h3 {
            margin-top: 0;
            color: #2563eb;
        }

        .field {
            margin: 8px 0;
            overflow-wrap: anywhere;
        }

        .label {
            font-weight: bold;
            color: #334155;
        }

        .meta {
            margin-top: 15px;
            padding-top: 12px;
            border-top: 1px solid #e2e8f0;
            font-size: 12px;
            color: #64748b;
        }

        button {
            background: #dc2626;
            color: white;
            border: none;
            padding: 10px 18px;
            border-radius: 6px;
            cursor: pointer;
            margin-bottom: 25px;
        }

        button:hover {
            background: #b91c1c;
        }

        #count {
            font-weight: bold;
            color: #2563eb;
        }
    </style>
</head>

<body>

<h1>Classroom POST Dashboard</h1>

<p class="subtitle">
    Live incoming requests |
    Total received: <span id="count">0</span>
</p>

<button onclick="clearMessages()">Clear All Cards</button>

<div class="cards" id="cards"></div>

<script>

async function loadMessages() {
    try {
        const response = await fetch("/messages");
        const messages = await response.json();

        document.getElementById("count").textContent =
            messages.length;

        const container = document.getElementById("cards");
        container.innerHTML = "";

        messages.slice().reverse().forEach((msg, index) => {

            const card = document.createElement("div");
            card.className = "card";

            const title = document.createElement("h3");
            title.textContent = "POST #" + msg.id;
            card.appendChild(title);

            Object.entries(msg.payload).forEach(([key, value]) => {
                const field = document.createElement("div");
                field.className = "field";

                const label = document.createElement("span");
                label.className = "label";
                label.textContent = key + ": ";

                const text = document.createElement("span");
                text.textContent = typeof value === "object"
                    ? JSON.stringify(value)
                    : String(value);

                field.appendChild(label);
                field.appendChild(text);
                card.appendChild(field);
            });

            const meta = document.createElement("div");
            meta.className = "meta";

            meta.textContent =
                "IP: " + msg.ip +
                " | Received: " + msg.time;

            card.appendChild(meta);
            container.appendChild(card);
        });

    } catch (error) {
        console.error("Unable to load messages:", error);
    }
}

async function clearMessages() {
    if (!confirm("Clear all cards?")) return;

    await fetch("/clear", {method: "POST"});
    loadMessages();
}

loadMessages();
setInterval(loadMessages, 2000);

</script>

</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/post", methods=["POST"])
def receive_post():

    # Accept JSON or form-data payloads
    if request.is_json:
        payload = request.get_json(silent=True)
    else:
        payload = request.form.to_dict(flat=True)

    if not isinstance(payload, dict):
        return jsonify({
            "status": "error",
            "message": "Payload must be a dictionary"
        }), 400

    sender_ip = request.remote_addr

    with lock:
        message = {
            "id": messages[-1]["id"] + 1 if messages else 1,
            "ip": sender_ip,
            "time": datetime.now().strftime("%H:%M:%S"),
            "payload": payload
        }

        messages.append(message)

    print(f"POST received from {sender_ip}: {payload}")

    return jsonify({
        "status": "success",
        "message": "Payload received!",
        "id": message["id"]
    }), 201


@app.route("/messages", methods=["GET"])
def get_messages():
    with lock:
        return jsonify(list(messages))


@app.route("/clear", methods=["POST"])
def clear_messages():
    with lock:
        messages.clear()

    return jsonify({"status": "cleared"})


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5550,
        debug=False,
        threaded=True
    )