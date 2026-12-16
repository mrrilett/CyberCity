# import all of our stuff (libraries, modules, etc.)
import requests
import time
import customtkinter as ccgui

# list our server address and port number
# this is where our server will be running
SERVER = "http://<replace this with your server IP>:5550"

# create the GUI
app = ccgui.CTk()
app.title("Live Share Windmill Demo")

# entries for the windmill data
direction_entry = ccgui.CTkEntry(app, placeholder_text="Windmill Direction")
speed_entry = ccgui.CTkEntry(app, placeholder_text="Windmill Speed")
heading_entry = ccgui.CTkEntry(app, placeholder_text="Windmill Heading")

# pack and place the entries in the GUI
direction_entry.pack(pady=10)
speed_entry.pack(pady=10)
heading_entry.pack(pady=10)


#send payload function (for the button)
def send_payload():
    # get the values from the entries
    direction = direction_entry.get()
    speed = speed_entry.get()
    heading = heading_entry.get()

    # create the payload
    payload = {"name": "Windmill", 
               "speed": speed, 
               "direction": direction,
               "heading": heading,
               "status": "Connected"}

    # post to the server (the payload)
    #requests.post(SERVER, data=payload)

    # confirm that it worked
    print("Data sent to server: \n\n", payload)
          
# button to send the payload to the server
update_button = ccgui.CTkButton(app, text="Update Windmill Data", command=send_payload)
update_button.pack(pady=10)

# mainloop()
app.mainloop()