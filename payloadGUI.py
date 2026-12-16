import customtkinter as ctk
import requests
import json
import threading

# Appearance
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Create window
app = ctk.CTk()
app.title("Flask POST Client")
app.geometry("500x520")

# Title
title = ctk.CTkLabel(
    app,
    text="FLASK POST CLIENT",
    font=("Arial", 24, "bold")
)
title.pack(pady=20)

# Server Address
ctk.CTkLabel(app, text="SERVER ADDRESS").pack()

address_entry = ctk.CTkEntry(
    app,
    width=350,
    placeholder_text="e.g. 10.135.3.XX"
)
address_entry.pack(pady=5)

# Server Port
ctk.CTkLabel(app, text="SERVER PORT").pack(pady=(10, 0))

port_entry = ctk.CTkEntry(
    app,
    width=350
)
port_entry.insert(0, "5550")
port_entry.pack(pady=5)

# JSON Payload
ctk.CTkLabel(app, text="PAYLOAD (JSON)").pack(pady=(10, 0))

payload_entry = ctk.CTkTextbox(
    app,
    width=350,
    height=150
)
payload_entry.pack(pady=5)

# Example payload
payload_entry.insert(
    "1.0",
    '{\n    "device": "traffic_light",\n    "status": "green"\n}'
)

# Status label
status_label = ctk.CTkLabel(
    app,
    text="Ready to send",
    wraplength=400
)
status_label.pack(pady=10)


def send_post():
    address = address_entry.get().strip()
    port = port_entry.get().strip()
    payload_text = payload_entry.get("1.0", "end").strip()

    # Validate server information
    if not address or not port:
        status_label.configure(text="Enter server address and port.")
        return

    try:
        port_number = int(port)
        if not 1 <= port_number <= 65535:
            raise ValueError
    except ValueError:
        status_label.configure(text="Invalid port number.")
        return

    # Validate JSON
    try:
        payload = json.loads(payload_text)
        if not isinstance(payload, dict):
            status_label.configure(text="Payload must be a JSON object.")
            return
    except json.JSONDecodeError:
        status_label.configure(text="Invalid JSON format!")
        return

    url = f"http://{address}:{port_number}/post"

    status_label.configure(text="Sending...")
    send_button.configure(state="disabled")

    def request_worker():
        try:
            response = requests.post(
                url,
                json=payload,
                timeout=5
            )
            message = (
                f"HTTP {response.status_code}: "
                f"{response.text[:150]}"
            )
        except requests.exceptions.RequestException as error:
            message = f"Connection error: {error}"

        # Update GUI on the main thread
        def finish():
            status_label.configure(text=message)
            send_button.configure(state="normal")

        app.after(0, finish)

    threading.Thread(target=request_worker, daemon=True).start()


# Send button
send_button = ctk.CTkButton(
    app,
    text="SEND POST",
    width=200,
    height=40,
    command=send_post
)
send_button.pack(pady=10)

# Run application
app.mainloop()