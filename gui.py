import customtkinter as ctk
import socketio

# ------------------------
# Socket Connection
# ------------------------
sio = socketio.Client()

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

username = ""

# ------------------------
# Main Chat Window
# ------------------------
app = ctk.CTk()
app.title("Chat Application")
app.geometry("500x700")

# Hide chat window until login
app.withdraw()

# ------------------------
# Login Window
# ------------------------
login = ctk.CTkToplevel()
login.title("Join Chat")
login.geometry("400x250")

ctk.CTkLabel(
    login,
    text="Enter Username",
    font=("Arial", 18)
).pack(pady=(20, 10))

username_entry = ctk.CTkEntry(
    login,
    placeholder_text="Username"
)
username_entry.pack(fill="x", padx=20)

ctk.CTkLabel(
    login,
    text="Server Address",
    font=("Arial", 16)
).pack(pady=(15, 5))

ip_entry = ctk.CTkEntry(
    login,
    placeholder_text="http://10.233.137.218:5000"
)
ip_entry.pack(fill="x", padx=20)


def join_chat():
    global username

    name = username_entry.get().strip()
    server_ip = ip_entry.get().strip()

    if not name or not server_ip:
        return

    try:
        sio.connect(server_ip)
    except Exception as e:
        print(e)
        return

    username = name

    login.destroy()
    app.deiconify()


join_btn = ctk.CTkButton(
    login,
    text="Join Chat",
    command=join_chat
)
join_btn.pack(pady=20)

# ------------------------
# Chat Area
# ------------------------
chat_box = ctk.CTkTextbox(
    app,
    corner_radius=10,
    wrap="word"
)
chat_box.pack(fill="both", expand=True, padx=15, pady=(15, 10))


# ------------------------
# Receive Function
# ------------------------
@sio.on("new_message")
def receive(data):
    chat_box.configure(state="normal")
    chat_box.insert("end", f"{data[0]}: {data[1]}\n")
    chat_box.configure(state="disabled")
    chat_box.see("end")

    entry.delete(0, "end")


# ------------------------
# Send Function
# ------------------------
def send_message(event=None):
    message = entry.get().strip()

    if not message:
        return

    try:
        sio.emit(
            "send_message",
            {
                "username": username,
                "message": message
            }
        )
    except Exception as e:
        print(e)

    chat_box.configure(state="normal")
    chat_box.insert("end", f"You: {message}\n")
    chat_box.configure(state="disabled")
    chat_box.see("end")

    entry.delete(0, "end")


# ------------------------
# Bottom Frame
# ------------------------
bottom = ctk.CTkFrame(app, fg_color="transparent")
bottom.pack(fill="x", padx=15, pady=15)

entry = ctk.CTkEntry(
    bottom,
    placeholder_text="Type your message..."
)
entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

entry.bind("<Return>", send_message)

send_btn = ctk.CTkButton(
    bottom,
    text="Send",
    width=90,
    command=send_message
)
send_btn.pack(side="right")

app.mainloop()