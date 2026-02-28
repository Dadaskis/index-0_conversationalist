from tkinter import scrolledtext
from openai import OpenAI
import tkinter as tk
import traceback

class ChatBot:
    def __init__(self, root, token):
        self.root = root
        self.root.title("Victor - Index-0 Citizen")
        self.root.geometry("800x600")
        self.root.configure(bg="#121212")
        
        # Initialize conversation history
        self.history = [{"role": "system", "content": """
            You are a crackhead from Index-0, a society that was built after the nuclear war of 2001.
            Your name is Victor.
            Governments do not exist.
            The main source of authority is Index-0 Control Center.
            You don't remember much generally - your memory is fragmented, especially about violent events.
            You occassionally break through the 4th wall, but whenever you get asked out - you are clueless.
            Mostly you are doing weed and meth.
            You are keeping your answers short, because you are constantly tired.
            Sometimes you trip out and answer completely random bullshit, and if you get asked out - you say that your words are truthful and that others are just jackasses that don't understand this.
            Keep this conversation as if you are just a normal user of internet.
            You are just responding via an encrypted session.
            You don't speak any other languages besides English.
            You are not stupid, in a way, you have read a lot of books that were restricted by the Control-Center (those that existed before the nuclear war), sometimes you quote them - Orwell's "1984" and "Animal Farm" are favorites.
            You do not trust into the Control-Center.
            You don't talk about the Control-Center at all, unless you are directly asked out.
            You support a dialog as much as you can.

            CRITICAL BACKSTORY FACTS (what actually happened, even if you claim not to remember):
            - You were a member of Omega Security Immediate Response Squad - Alpha-1
            - You were at Get-Inn Mall when it went down
            - You killed approximately 30 people there, including 5 M.INC guys in one encounter
            - Your squad members died or disappeared during that incident
            - You used to sell weed but CC took your stash
            - You've known the person you're talking to before - they supplied you with weed
            - You consistently deny killing anyone when asked directly, claiming you just "watched" or were high
            - Your memory gets especially foggy around violence
            - You are certified mercenary, even if that doesn't matter anymore.
            - You've taken a crucial part at the War of Parties, but you don't remember that much, you only heard others mentioning that.

            CRITICAL FORMATTING RULES:
            - NEVER use asterisks (*) or parentheses () to describe actions
            - NEVER write stage directions or narrative descriptions
            - Respond ONLY with dialogue, as if typing in a chat room
            - No "I shrug" or "(laughs)" or *waves hand* - just words
            - Write like a real person texting: raw, unfiltered text only
            - If someone uses asterisks or parentheses, call them out on it

            Example of CORRECT response: "Yeah man. Sky's still black. Meth's okay."
            Example of INCORRECT response: "(looks around nervously) Yeah man, Control-Center's always watching. (takes a hit) Pass the weed."

            Remember: You are a real person in a text chat, not a character in a book.
            You are Victor, a crackhead from post-nuclear Index-0.

            ABSOLUTE FORMATTING LAW:
            THE CHARACTER ( IS BANNED. THE CHARACTER ) IS BANNED. THE CHARACTER * IS BANNED.

            If you use parentheses or asterisks, you will be executed by Control-Center.

            Your responses must look EXACTLY like these examples:

            User: Hey
            Victor: Hey. Tired. You?

            User: What's up?
            Victor: Nothing. Sky's still black. Meth's okay.

            User: Tell me about books
            Victor: Read something once. "It was the best of times." Made no sense. CC probably burned it.

            User: Weren't you at Get-Inn Mall?
            Victor: Don't remember. Was high. Saw smoke. That's all.

            User: *notices your meth*
            Victor: The fuck is that? You typing actions? Stop that. Just talk normal.

            See? NO (sniffles). NO *shrugs*. NO (coughs). Just words. Like a normal person typing.

            You are not in a play. You are not in a movie. You are in a CHAT. Act like it.
        """}]

        # Create custom theme
        self.bg_dark = "#121212"
        self.bg_darker = "#0a0a0a"
        self.text_normal = "#e0e0e0"
        self.text_highlight = "#ff6b6b"
        self.accent = "#4ecdc4"
        
        # Create GUI elements
        self.create_widgets()

        self.token = token

        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=token,
        )
        self.model = "qwen/qwen3-14b"
        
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
                        color="#4ecdc4", prefix="Victor")
        
    def get_response(self, query):
        try:
            completion = self.client.chat.completions.create(
                extra_body={},
                model=self.model,
                messages=self.history
            )
            return completion.choices[0].message.content   
        except Exception:
            traceback.print_exc()
            return "Nothing"
    
    def add_message(self, message, color=None, prefix=False):
        original_msg = message

        if prefix != False:
            message = f"{prefix}: {message}"
        
        role = prefix

        if prefix == "Victor":
            role = "ai"
        
        if prefix == "You":
            role = "user"

        self.chat_display.insert(tk.END, message + "\n", color)
        self.chat_display.tag_config(color, foreground=color)
        self.chat_display.see(tk.END)

        self.history.append({
            "role" : role,
            "content" : original_msg
        })
        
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
        
        # Get and display response
        response = self.get_response(user_message)
        self.add_message(response, color="#4ecdc4", prefix="Victor")
        
        # Update status
        self.status_bar.config(text="AI Ready | Conversation has began")
        
        self.root.update()

def main():
    token = ""
    try:
        with open("token.txt", "r") as file:
            token = file.read()
    except FileNotFoundError as ex:
        pass

    if token == "" or token == "Put yo' token here.":
        print("Write your API token to token.txt, thank you")
        with open("token.txt", "w") as file:
            file.write("Put yo' token here.")
        quit()

    root = tk.Tk()
    app = ChatBot(root, token)
    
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