import requests
import time
import customtkinter as ctk
import random
import threading
import queue

# Server address
SERVER = "http://10.135.3.160:5550/post"

# Create the GUI
app = ctk.CTk()
app.title("Bridge Controller")

# Initial random values
r = random.randint(1, 5)
n = random.randint(0, 100)    # Cars per 5 minutes
x = random.randint(0, 100)    # Median speed
y = random.randint(0, 30)     # Ships per day
s = random.randint(0, 10)
l = random.randint(0, 10)
m = random.randint(0, 10)

b = "Open"

# Thread-safe queue for GUI updates
updates = queue.Queue()


# ============= THREADED UPDATE FUNCTIONS ==============

def update_cars():
    global n

    while True:
        time.sleep(300)  # 5 minutes
        n = random.randint(0, 100)
        updates.put(("cars", n))


def update_speed():
    global x

    while True:
        time.sleep(120)  # 2 minutes
        x = random.randint(20, 70)
        updates.put(("speed", x))


def update_ships():
    global y

    while True:
        time.sleep(1200)  # 20 minutes
        y = random.randint(0, 100)
        updates.put(("ships", y))


# Update GUI labels safely on the main thread
def process_updates():
    while not updates.empty():
        item, value = updates.get_nowait()

        if item == "cars":
            label.configure(text=value)

        elif item == "speed":
            label2.configure(text=f"{value} km/h")

        elif item == "ships":
            label3.configure(text=value)

    app.after(100, process_updates)


# ============= BRIDGE FUNCTIONS ==============

def change_angle(value):
    slider_value = int(value)

    slider_label.configure(
        text=f"Angle of opening the bridge: {slider_value} degrees"
    )

    return slider_value


def open_bridge():
    global b
    b = "Open"
    payload_function()


def close_bridge():
    global b
    b = "Closed"
    payload_function()


def checkbox_event():
    print("checkbox toggled, current value:", check_var.get())


def checkbox_event2():
    print("checkbox toggled, current value:", check_var2.get())


# ============= PAYLOAD FUNCTION ==============

def payload_function():

    payload = {
        "name": "bridge",
        "open/close": b,
        "angle of opening the bridge": f"{int(slider.get())}°",
        "number of cars per 5 minute": n,
        "median speed of cars": f"{x} km/h",
        "number of ships per day": y,
        "median sizes of ships": 55
    }

    # Send the payload in a background thread
    def send_request():
        try:
            requests.post(SERVER, data=payload, timeout=5)
            print("Data sent to server:", payload)

        except requests.RequestException as e:
            print("Error sending payload:", e)

    threading.Thread(target=send_request, daemon=True).start()


# ============= GUI ELEMENTS ==============

open_close = ctk.CTkLabel(app, text="open/close")

check_var = ctk.StringVar(value="on")

checkbox = ctk.CTkCheckBox(
    app,
    text="Open Bridge",
    command=checkbox_event,
    variable=check_var,
    onvalue="on",
    offvalue="off"
)

check_var2 = ctk.StringVar(value="on")

checkbox2 = ctk.CTkCheckBox(
    app,
    text="Close Bridge",
    command=checkbox_event2,
    variable=check_var2,
    onvalue="on",
    offvalue="off"
)

slider = ctk.CTkSlider(
    app,
    from_=0,
    to=90,
    number_of_steps=90,
    command=change_angle
)

number_of_cars = ctk.CTkLabel(
    app,
    text="number of cars per 5 minute"
)

label = ctk.CTkLabel(app, text=n)

median_speed = ctk.CTkLabel(
    app,
    text="median speed of cars"
)

label2 = ctk.CTkLabel(app, text=f"{x} km/h")

number_of_ships = ctk.CTkLabel(
    app,
    text="number of ships per day"
)

label3 = ctk.CTkLabel(app, text=y)

sizes_large = ctk.CTkLabel(
    app,
    text="median sizes of ships"
)

label4 = ctk.CTkLabel(app, text=l)

sizes_medium = ctk.CTkLabel(
    app,
    text="median sizes of ships"
)

label5 = ctk.CTkLabel(app, text=m)

sizes_small = ctk.CTkLabel(
    app,
    text="median sizes of ships"
)

label6 = ctk.CTkLabel(app, text=s)

slider_label = ctk.CTkLabel(
    app,
    text="Angle of opening the bridge: 0°"
)


# ============= GUI GRID ==============

open_close.grid(
    row=1, column=1, columnspan=2, padx=10, pady=10
)

checkbox.grid(
    row=2, column=0, padx=10, pady=10
)

checkbox2.grid(
    row=2, column=3, padx=10, pady=10
)

slider.grid(
    row=3, column=1, columnspan=2, padx=10, pady=10
)

slider_label.grid(
    row=4, column=1, columnspan=2, padx=10, pady=10
)

number_of_cars.grid(
    row=5, column=0, padx=10, pady=10
)

label.grid(
    row=5, column=2, padx=10, pady=10
)

median_speed.grid(
    row=6, column=0, padx=10, pady=10
)

label2.grid(
    row=6, column=2, padx=10, pady=10
)

number_of_ships.grid(
    row=7, column=0, padx=10, pady=10
)

label3.grid(
    row=7, column=2, padx=10, pady=10
)

sizes_large.grid(
    row=8, column=0, padx=10, pady=10
)

label4.grid(
    row=8, column=2, padx=10, pady=10
)

sizes_medium.grid(
    row=9, column=0, padx=10, pady=10
)

label5.grid(
    row=9, column=2, padx=10, pady=10
)

sizes_small.grid(
    row=10, column=0, padx=10, pady=10
)

label6.grid(
    row=10, column=2, padx=10, pady=10
)

button = ctk.CTkButton(
    app,
    text="Send Payload",
    command=payload_function
)

button.grid(row=11, column=1, columnspan=2, padx=10, pady=10)


# ============= START BACKGROUND THREADS ==============

threading.Thread(target=update_cars,daemon=True).start()

threading.Thread(target=update_speed,daemon=True).start()

threading.Thread(target=update_ships,daemon=True).start()

# Start processing updates
app.after(100, process_updates)

# Start GUI
app.mainloop()