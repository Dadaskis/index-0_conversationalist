import tkinter as tk
from tkinter import scrolledtext
import random
import time

class ChatBot:
    def __init__(self, root):
        self.root = root
        self.root.title("Victor - Index-0 Citizen")
        self.root.geometry("800x600")
        self.root.configure(bg="#121212")
        
        # Create custom theme
        self.bg_dark = "#121212"
        self.bg_darker = "#0a0a0a"
        self.text_normal = "#e0e0e0"
        self.text_highlight = "#ff6b6b"
        self.accent = "#4ecdc4"
        
        # Create GUI elements
        self.create_widgets()
        
        # Initialize conversation history
        self.history = []
        
    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg=self.bg_darker, height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        header_label = tk.Label(
            header_frame, 
            text="Victor - Index-0 Citizen",
            bg=self.bg_darker,
            fg=self.accent,
            font=("Courier", 14, "bold"),
            anchor="w"
        )
        header_label.pack(padx=20, pady=10)
        
        # Chat display
        self.chat_display = scrolledtext.ScrolledText(
            self.root,
            bg=self.bg_dark,
            fg=self.text_normal,
            font=("Courier", 10),
            wrap=tk.WORD,
            padx=10,
            pady=10,
            borderwidth=0,
            highlightthickness=0
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Input frame
        input_frame = tk.Frame(self.root, bg=self.bg_dark)
        input_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.user_input = tk.Entry(
            input_frame,
            bg=self.bg_darker,
            fg=self.text_normal,
            font=("Courier", 10),
            insertbackground=self.accent,
            relief=tk.FLAT,
            highlightthickness=0
        )
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=5)
        self.user_input.bind("<Return>", self.send_message)
        
        send_button = tk.Button(
            input_frame,
            text="SEND",
            command=self.send_message,
            bg=self.accent,
            fg=self.bg_dark,
            font=("Courier", 10, "bold"),
            relief=tk.FLAT,
            padx=15,
            pady=2
        )
        send_button.pack(side=tk.RIGHT, padx=(5, 0))
        
        # Status bar
        self.status_bar = tk.Label(
            self.root,
            text="AI Ready | Ready to talk and fall down the pit of loneliness?",
            bg=self.bg_darker,
            fg="#666666",
            font=("Courier", 8),
            anchor="w",
            padx=10
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Initial message
        self.add_message("Hello, name's Victor.",
                        color="#4ecdc4", prefix="VICTOR")
        
    def get_response(self, query):
        better_response = f"Nothing"
        return better_response
    
    def add_message(self, message, color=None, prefix=False):
        if prefix != False:
            message = f"{prefix}: {message}"
        self.chat_display.insert(tk.END, message + "\n", color)
        self.chat_display.tag_config(color, foreground=color)
        self.chat_display.see(tk.END)
        
    def send_message(self, event=None):
        user_message = self.user_input.get()
        if not user_message.strip():
            return
            
        # Clear input
        self.user_input.delete(0, tk.END)
        
        # Add user message
        self.add_message(user_message, color="#ff6b6b", prefix="You")
        
        # Add typing indicator
        self.status_bar.config(text="AI Processing...")
        self.root.update()
        
        # Simulate AI thinking time
        time.sleep(0.5)
        
        # Get and display response
        response = self.get_response(user_message)
        self.add_message(response, color="#4ecdc4", prefix="Victor")
        
        # Update status
        self.status_bar.config(text="AI Ready | Conversation has began")
        
        self.root.update()

def main():
    root = tk.Tk()
    app = ChatBot(root)
    
    # Configure the main window
    root.configure(bg="#121212")
    
    # Handle window closing
    def on_closing():
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    # Run the application
    root.mainloop()

if __name__ == "__main__":
    main()