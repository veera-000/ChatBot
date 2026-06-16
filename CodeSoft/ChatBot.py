import tkinter as tk
from tkinter import scrolledtext
import datetime

# Bot response function
def chatbot_response(user_input):
    user_input = user_inAput.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you today?"

    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking."

    elif "your name" in user_input:
        return "I am an AI Chatbot created for CodSoft Internship."

    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        return f"Current time is {current_time}"

    elif "date" in user_input:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        return f"Today's date is {current_date}"

    elif "bye" in user_input:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I didn't understand that."

# Send message
def send_message():
    user_message = entry_box.get()

    if user_message.strip() == "":
        return

    chat_area.insert(tk.END, "You: " + user_message + "\n", "user")
    
    response = chatbot_response(user_message)

    chat_area.insert(tk.END, "Bot: " + response + "\n\n", "bot")

    entry_box.delete(0, tk.END)

# Main window
window = tk.Tk()
window.title("AI Chatbot")
window.geometry("600x500")
window.configure(bg="#1e1e1e")

title_label = tk.Label(
    window,
    text="AI CHATBOT",
    font=("Arial", 18, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title_label.pack(pady=10)

# Chat area
chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    width=70,
    height=20,
    font=("Arial", 12),
    bg="#2d2d2d",
    fg="white"
)

chat_area.pack(pady=10)

chat_area.insert(tk.END, "Bot: Hello! I am your AI Chatbot.\n\n", "bot")
# Text colors
chat_area.tag_config("user", foreground="cyan")
chat_area.tag_config("bot", foreground="lightgreen")

# Input frame
input_frame = tk.Frame(window, bg="#1e1e1e")
input_frame.pack(pady=10)

# Entry box
entry_box = tk.Entry(
    input_frame,
    width=40,
    font=("Arial", 12)
)

entry_box.pack(side=tk.LEFT, padx=10)

# Send button
send_button = tk.Button(
    input_frame,
    text="Send",
    command=send_message,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold")
)

send_button.pack(side=tk.LEFT)

clear_button = tk.Button(
    input_frame,
    text="Clear",
    command=lambda: chat_area.delete('1.0', tk.END),
    bg="red",
    fg="white"
)

clear_button.pack(side=tk.LEFT, padx=5)

window.bind('<Return>', lambda event: send_message())
window.mainloop()