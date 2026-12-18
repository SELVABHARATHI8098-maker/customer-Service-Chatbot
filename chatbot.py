
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

def get_bot_response(message):
    message = message.lower()

    if any(word in message for word in ["hi", "hello", "hey"]):
        return "Hello! 👋 Welcome to Customer Support. How can I help you?"

    elif "price" in message or "product" in message:
        return "Our products have different prices. Please visit our products section."

    elif "order" in message:
        return "Please share your Order ID to check your order status."

    elif "payment" in message:
        return "We accept UPI, Credit Cards, Debit Cards and Net Banking."

    elif "refund" in message:
        return "Refunds are usually processed within 5-7 business days."

    elif "delivery" in message or "shipping" in message:
        return "Standard delivery usually takes 3-5 business days."

    elif "cancel" in message:
        return "Please provide your Order ID to request cancellation."

    elif "contact" in message or "support" in message:
        return "Contact our support team at support@example.com."

    elif "thank" in message:
        return "You're welcome! 😊 Happy to help."

    elif "bye" in message:
        return "Thank you for contacting us. Have a great day! 👋"

    else:
        return "Sorry, I couldn't understand that. Please try asking about orders, payments, refunds or delivery."


def send_message(event=None):
    message = user_input.get().strip()

    if message:
        chat_area.config(state=tk.NORMAL)

        time = datetime.now().strftime("%H:%M")

        chat_area.insert(tk.END, f"\nYou ({time}):\n", "user")
        chat_area.insert(tk.END, message + "\n")

        response = get_bot_response(message)

        chat_area.insert(tk.END, f"\nAssistant ({time}):\n", "bot")
        chat_area.insert(tk.END, response + "\n")

        chat_area.config(state=tk.DISABLED)
        chat_area.see(tk.END)

        user_input.delete(0, tk.END)


def clear_chat():
    chat_area.config(state=tk.NORMAL)
    chat_area.delete("1.0", tk.END)
    chat_area.insert(tk.END, "Welcome! How can I help you today?\n")
    chat_area.config(state=tk.DISABLED)


# Main Window
root = tk.Tk()
root.title("Customer Service Chatbot")
root.geometry("550x650")
root.configure(bg="#eaf2f8")

# Header
header = tk.Label(
    root,
    text="🤖 Customer Support Assistant",
    font=("Arial", 18, "bold"),
    bg="#154360",
    fg="white",
    pady=20
)
header.pack(fill=tk.X)

# Subtitle
subtitle = tk.Label(
    root,
    text="We are here to help you!",
    font=("Arial", 10),
    bg="#d6eaf8",
    fg="#154360",
    pady=8
)
subtitle.pack(fill=tk.X)

# Chat Area
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 11),
    bg="white",
    fg="#212f3d",
    padx=12,
    pady=12,
    state=tk.DISABLED
)
chat_area.pack(padx=15, pady=15, fill=tk.BOTH, expand=True)

chat_area.tag_config("user", foreground="#2471a3", font=("Arial", 11, "bold"))
chat_area.tag_config("bot", foreground="#117864", font=("Arial", 11, "bold"))

# Input Area
input_frame = tk.Frame(root, bg="#eaf2f8")
input_frame.pack(fill=tk.X, padx=15, pady=10)

user_input = tk.Entry(
    input_frame,
    font=("Arial", 12),
    relief=tk.SOLID,
    bd=1
)
user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=10, padx=5)

user_input.bind("<Return>", send_message)

send_button = tk.Button(
    input_frame,
    text="Send ➤",
    font=("Arial", 11, "bold"),
    bg="#2874a6",
    fg="white",
    command=send_message,
    padx=15,
    pady=8
)
send_button.pack(side=tk.RIGHT)

# Clear Button
clear_button = tk.Button(
    root,
    text="Clear Chat",
    font=("Arial", 10, "bold"),
    bg="#c0392b",
    fg="white",
    command=clear_chat
)
clear_button.pack(pady=8)

# Welcome Message
clear_chat()

root.mainloop()
