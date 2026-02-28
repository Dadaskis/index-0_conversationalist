# index-0_conversationalist

<p align="center">
	<img src="example.png" width="300" alt="Nice image over here...">
</p>

A dark-themed chat interface for conversing with Victor, an AI character from the post-nuclear society of Index-0.

## Overview

This application provides a text-based chat interface to interact with Victor, an AI persona with a distinct personality shaped by life in a post-apocalyptic world. Victor is a crackdenizen of Index-0, a society built after the nuclear war of 2001. He is characterized by his drug use, fragmented memories, occasional fourth-wall breaks, and distrust of the Index-0 Control Center.

The project emphasizes strict adherence to dialogue-only responses, simulating a raw, unfiltered text chat experience without narrative descriptions or action indicators.

## Features

- Clean, dark-themed GUI built with Tkinter
- Scrollable chat history display
- Persistent conversation memory within the session
- Strict formatting enforcement for character responses
- Customizable system prompt defining Victor's complete backstory and behavior
- Status bar for connection and processing states

## How It Works

The application connects to an AI model via the OpenRouter API. Each conversation begins with a detailed system prompt that establishes Victor's identity, history, and most importantly, the strict formatting rules he must follow. The user's messages and Victor's responses are appended to the conversation history, maintaining context throughout the session.

The interface itself is minimalistic, focusing on the text exchange. The chat display uses a monospaced Courier font and a dark color scheme to enhance readability.

## Setup

1.  **Obtain an API Key:** You need an API key from OpenRouter. Sign up at [https://openrouter.ai/](https://openrouter.ai/) to get one.
2.  **Create a `token.txt` file:** In the same directory as the script, create a file named `token.txt`. Or you can just run a program to create that file, you are *that* lazy.
3.  **Add your API Key:** Paste your OpenRouter API key into `token.txt`. Save the file.
4.  **Install Dependencies:** Ensure you have the `openai` Python library installed. You can install it using pip:

    ```bash
    pip install openai
    ```

5.  **Run the application:**

    ```bash
    python main.py
    ```

If you run the application without setting up the `token.txt` file first, a placeholder file will be created for you with instructions.

## Configuration

The character's personality and rules are defined within the `system` role message in the `__init__` method of the `ChatBot` class. You can modify this prompt to adjust Victor's behavior, backstory, or the formatting rules he must follow.

The AI model used is set to `"qwen/qwen3-14b"` but can be changed to any model available on OpenRouter by modifying the `self.model` variable.

## Note on Character Formatting

The system prompt for Victor includes strict instructions to avoid using parentheses or asterisks for actions or stage directions. This is to ensure the chat feels like a real-time text conversation between two people. Responses are intended to be only dialogue.

## License

MIT License. Happiness to everyone!