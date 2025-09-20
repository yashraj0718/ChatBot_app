import tkinter as tk
from datetime import datetime

# Simple memory
memory = {"name": None}

# Chatbot logic
def get_response(text):
    text = text.lower()
    
    if "my name is" in text:
        memory["name"] = text.split()[-1].capitalize()
        return f"Nice to meet you, {memory['name']}!"
    
    if "hello" in text or "hi" in text:
        name = memory["name"] if memory["name"] else ""
        return f"Hello {name}!" if name else "Hello!"
    
    if "your name" in text:
        return "I am ChatPy!"
    
    if "time" in text:
        return datetime.now().strftime("Current time: %H:%M:%S")
    
    if "bye" in text or "exit" in text:
        return "Goodbye!"
    
    return "I don't understand."

# Send message
def send_message(event=None):
    user_input = entry.get()
    if not user_input:
        return
    chat_window.insert(tk.END, f"You: {user_input}\n")
    entry.delete(0, tk.END)
    
    response = get_response(user_input)
    chat_window.insert(tk.END, f"ChatPy: {response}\n\n")
    chat_window.yview(tk.END)
    
    if response == "Goodbye!":
        root.after(1000, root.destroy)

# GUI
root = tk.Tk()
root.title("Simple ChatPy")
root.geometry("400x500")

chat_window = tk.Text(root, font=("Arial", 12))
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(padx=10, pady=5, fill=tk.X)
entry.bind("<Return>", send_message)

send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(pady=5)

root.mainloop()
