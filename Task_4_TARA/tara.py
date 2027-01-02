
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import random
import re

# ==========================================
# TARA - PERSONAL DESKTOP CHATBOT
# Developer: Harshini Chade
# Project: CodeAlpha Python Programming
# ==========================================

BG = "#101411"
PANEL = "#191F1B"
CARD = "#222B25"
GREEN = "#B6F36B"
GOLD = "#E7C77A"
WHITE = "#F3F5F0"
MUTED = "#929B91"

root = tk.Tk()
root.title("TARA | Personal Desktop Companion")
root.geometry("900x650")
root.minsize(650, 500)
root.configure(bg=BG)

# Maximize on Windows
try:
    root.state("zoomed")
except tk.TclError:
    pass

root.grid_columnconfigure(0, weight=1)
root.grid_rowconfigure(2, weight=1)

# ==========================================
# CHATBOT RESPONSE SYSTEM
# ==========================================

def get_response(message):

    text = message.lower().strip()
    words = set(re.findall(r"[a-z]+", text))

    if not text:
        return "Please type something so we can start chatting."

    # Greetings
    if words.intersection({"hi", "hello", "hey", "namaste"}):
        return random.choice([
            "Hello! Welcome to TARA. How can I help you?",
            "Hey there! Nice to meet you.",
            "Hi! What would you like to discuss today?"
        ])

    # Identity
    if "your name" in text or "who are you" in text:
        return (
            "I'm TARA – Thoughtful Assistant for Responsive "
            "Assistance. I was created by Harshini Chade."
        )

    # Developer
    if "who created you" in text or "who made you" in text:
        return "I was created by Harshini Chade using Python and Tkinter."

    # Conversation
    if "how are you" in text or "how r u" in text or "how are u" in text:
        return "I'm doing great! Thank you for asking. How are you?"

    if "thank" in text:
        return "You're welcome! I'm happy to help."

    if "good morning" in text:
        return "Good morning! Wishing you a productive day."

    if "good evening" in text:
        return "Good evening! Hope your day is going well."

    # Time and date
    if "time" in words:
        return "The current time is " + datetime.now().strftime("%I:%M %p")

    if "date" in words or "today" in words:
        return "Today's date is " + datetime.now().strftime("%d %B %Y")

    # Programming
    if "python" in text:
        return (
            "Python is a high-level programming language. "
            "It is used in automation, web development, "
            "data science, machine learning and AI."
        )

    if "sql" in words:
        return (
            "SQL stands for Structured Query Language. "
            "It is used to store, retrieve and manage data "
            "in relational databases."
        )

    if "programming" in text or "coding" in text:
        return (
            "Programming means giving instructions to a computer "
            "to perform tasks. Python is a good language to start with."
        )

    # Data Engineering
    if "data engineer" in text or "data engineering" in text:
        return (
            "A Data Engineer builds systems to collect, process, "
            "transform and store large amounts of data. "
            "Important skills include Python, SQL, databases, "
            "cloud platforms and data pipelines."
        )

    if "database" in text:
        return (
            "A database is an organised collection of data. "
            "MySQL, PostgreSQL and SQLite are examples."
        )

    if "machine learning" in text:
        return (
            "Machine Learning is a branch of AI that allows "
            "computers to learn patterns from data and make predictions."
        )

    if "artificial intelligence" in text or "what is ai" in text:
        return (
            "Artificial Intelligence (AI) is technology that enables "
            "machines to perform tasks that normally require human "
            "intelligence, such as understanding language and recognising patterns."
        )

    # Education and career
    if "study" in text or "studying" in text:
        return (
            "Try studying one topic at a time. Practise with examples "
            "and revise what you learned. Consistency matters!"
        )

    if "interview" in text:
        return (
            "Prepare your introduction, core technical concepts, "
            "projects and communication skills. Practise explaining "
            "your projects in your own words."
        )

    if "internship" in text:
        return (
            "An internship gives you practical experience. "
            "Build projects, maintain your GitHub profile and "
            "learn to explain your work confidently."
        )

    # Motivation
    if "motivation" in text or "motivate" in text:
        return (
            "Small progress every day creates big results. "
            "Keep learning and never stop improving!"
        )

    # Telugu responses
    if any(word in text for word in ["namaskaram", "ela unnav", "bagunnava"]):
        return "Namaskaram! Nenu TARA. Meeku ela help cheyagalanu?"

    if "telugu" in text:
        return (
            "Namaskaram! Nenu Telugu and English lo basic responses "
            "ivvagalanu. Mee question adagandi!"
        )

    # Help
    if "help" in words:
        return (
            "You can ask me about Python, SQL, Data Engineering, "
            "AI, databases, study tips, internships, time or date."
        )

    # Goodbye
    if words.intersection({"bye", "goodbye", "exit"}):
        return "Goodbye! Thank you for chatting with TARA. See you again!"

    # Unknown question
    return (
        "I don't have a programmed answer for that question yet. "
        "I'm a basic rule-based chatbot, so try asking about "
        "Python, SQL, Data Engineering, AI, studies or internships."
    )


# ==========================================
# CHAT DISPLAY
# ==========================================

def add_message(sender, message):

    chat_area.configure(state="normal")

    current_time = datetime.now().strftime("%I:%M %p")

    if sender == "YOU":
        chat_area.insert(
            tk.END, f"\nYOU  •  {current_time}\n", "user_label"
        )
        chat_area.insert(tk.END, message + "\n", "user_message")

    else:
        chat_area.insert(
            tk.END, f"\nTARA  •  {current_time}\n", "bot_label"
        )
        chat_area.insert(tk.END, message + "\n", "bot_message")

    chat_area.configure(state="disabled")
    chat_area.see(tk.END)

    # Save conversation to a local text file
    try:
        with open("tara_chat_history.txt", "a", encoding="utf-8") as file:
            file.write(f"{current_time} | {sender}: {message}\n")
    except OSError:
        pass


# ==========================================
# SEND MESSAGE
# ==========================================

def send_message(event=None):

    message = message_entry.get().strip()

    if not message:
        return "break"

    add_message("YOU", message)
    message_entry.delete(0, tk.END)

    response = get_response(message)

    root.after(300, lambda: add_message("TARA", response))

    return "break"


# ==========================================
# CLEAR CHAT
# ==========================================

def clear_chat():

    chat_area.configure(state="normal")
    chat_area.delete("1.0", tk.END)
    chat_area.configure(state="disabled")

    add_message(
        "TARA",
        "Your chat screen is clear. What would you like to discuss?"
    )


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=PANEL, height=75)
header.grid(row=0, column=0, sticky="ew")
header.grid_propagate(False)

tk.Label(
    header,
    text="✦",
    font=("Arial", 28, "bold"),
    fg=GREEN,
    bg=PANEL
).pack(side="left", padx=20)

title_frame = tk.Frame(header, bg=PANEL)
title_frame.pack(side="left", pady=12)

tk.Label(
    title_frame,
    text="TARA",
    font=("Arial", 20, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w")

tk.Label(
    title_frame,
    text="YOUR PERSONAL DESKTOP COMPANION",
    font=("Arial", 8, "bold"),
    fg=GREEN,
    bg=PANEL
).pack(anchor="w")

tk.Button(
    header,
    text="CLEAR CHAT",
    command=clear_chat,
    bg=CARD,
    fg=GOLD,
    activebackground=GREEN,
    activeforeground=BG,
    font=("Arial", 9, "bold"),
    relief="flat",
    padx=15,
    pady=9,
    cursor="hand2"
).pack(side="right", padx=20)


# ==========================================
# WELCOME SECTION
# ==========================================

welcome = tk.Frame(root, bg=BG)
welcome.grid(row=1, column=0, sticky="ew", padx=25, pady=12)

tk.Label(
    welcome,
    text="A LITTLE SPACE, JUST FOR YOU.",
    font=("Arial", 9, "bold"),
    fg=GREEN,
    bg=BG
).pack(anchor="w")

tk.Label(
    welcome,
    text="What's on your mind today?",
    font=("Arial", 21, "bold"),
    fg=WHITE,
    bg=BG
).pack(anchor="w", pady=4)

tk.Label(
    welcome,
    text="Ask a question, explore an idea, or simply say hello.",
    font=("Arial", 10),
    fg=MUTED,
    bg=BG
).pack(anchor="w")


# ==========================================
# CHAT AREA
# ==========================================

chat_frame = tk.Frame(root, bg=PANEL)
chat_frame.grid(
    row=2, column=0,
    sticky="nsew",
    padx=22, pady=8
)

chat_area = scrolledtext.ScrolledText(
    chat_frame,
    wrap=tk.WORD,
    font=("Arial", 11),
    bg=PANEL,
    fg=WHITE,
    insertbackground=GREEN,
    relief="flat",
    padx=18,
    pady=12,
    spacing3=8
)

chat_area.pack(fill="both", expand=True, padx=5, pady=5)

chat_area.tag_config(
    "user_label",
    foreground=GREEN,
    font=("Arial", 9, "bold")
)

chat_area.tag_config(
    "bot_label",
    foreground=GOLD,
    font=("Arial", 9, "bold")
)

chat_area.tag_config(
    "user_message",
    foreground=WHITE,
    font=("Arial", 11)
)

chat_area.tag_config(
    "bot_message",
    foreground=WHITE,
    font=("Arial", 11)
)

chat_area.configure(state="disabled")


# ==========================================
# MESSAGE INPUT
# ==========================================

input_frame = tk.Frame(root, bg=BG)
input_frame.grid(
    row=3, column=0,
    sticky="ew",
    padx=22, pady=(5, 18)
)

input_frame.grid_columnconfigure(0, weight=1)

message_entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    bg=CARD,
    fg=WHITE,
    insertbackground=GREEN,
    relief="flat",
    bd=0
)

message_entry.grid(
    row=0, column=0,
    sticky="ew",
    ipady=14,
    padx=(0, 10)
)

send_button = tk.Button(
    input_frame,
    text="SEND  ➤",
    command=send_message,
    bg=GREEN,
    fg=BG,
    activebackground=GOLD,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=24,
    pady=12,
    cursor="hand2"
)

send_button.grid(row=0, column=1)

message_entry.bind("<Return>", send_message)


# ==========================================
# START APPLICATION
# ==========================================

add_message(
    "TARA",
    "Welcome to TARA! I'm your personal desktop companion. "
    "Ask me about Python, SQL, Data Engineering, AI, studies or internships."
)

message_entry.focus_set()

root.mainloop()
