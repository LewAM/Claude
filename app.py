"""
YouTube Subscription Autoplay App

A simple GUI application with a play button that opens YouTube
and autoplays a video from your subscriptions.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import sys

from youtube_autoplay import YouTubeAutoplay


class YouTubeAutoplayApp:
    """Main application window for YouTube Subscription Autoplay."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("YouTube Subscription Player")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        # Center window on screen
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - 400) // 2
        y = (self.root.winfo_screenheight() - 300) // 2
        self.root.geometry(f"400x300+{x}+{y}")

        # Configure style
        self.style = ttk.Style()
        self.style.configure("Play.TButton", font=("Helvetica", 24))

        self.player = None
        self.is_playing = False

        self._create_widgets()

    def _create_widgets(self):
        """Create and arrange all GUI widgets."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title label
        title_label = ttk.Label(
            main_frame,
            text="YouTube Subscription Player",
            font=("Helvetica", 16, "bold")
        )
        title_label.pack(pady=(0, 10))

        # Description
        desc_label = ttk.Label(
            main_frame,
            text="Click the play button to open Chrome and\nautoplay a video from your subscriptions.",
            font=("Helvetica", 10),
            justify=tk.CENTER
        )
        desc_label.pack(pady=(0, 30))

        # Play button frame (for centering)
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(expand=True)

        # Play button
        self.play_button = tk.Button(
            button_frame,
            text="\u25B6",  # Unicode play symbol
            font=("Helvetica", 48),
            width=3,
            height=1,
            bg="#FF0000",  # YouTube red
            fg="white",
            activebackground="#CC0000",
            activeforeground="white",
            relief=tk.RAISED,
            bd=3,
            command=self._on_play_click
        )
        self.play_button.pack()

        # Status label
        self.status_label = ttk.Label(
            main_frame,
            text="Ready to play",
            font=("Helvetica", 10)
        )
        self.status_label.pack(pady=(20, 0))

        # Note about login
        note_label = ttk.Label(
            main_frame,
            text="Note: Make sure you're logged into YouTube in Chrome",
            font=("Helvetica", 8),
            foreground="gray"
        )
        note_label.pack(pady=(10, 0))

    def _on_play_click(self):
        """Handle play button click."""
        if self.is_playing:
            return

        self.is_playing = True
        self.play_button.config(state=tk.DISABLED, bg="#666666")
        self.status_label.config(text="Opening YouTube...")

        # Run in separate thread to keep GUI responsive
        thread = threading.Thread(target=self._play_video, daemon=True)
        thread.start()

    def _play_video(self):
        """Play video in background thread."""
        try:
            self.player = YouTubeAutoplay()

            self._update_status("Loading Chrome...")
            success = self.player.play_subscription_video()

            if success:
                self._update_status("Video is playing!")
            else:
                self._update_status("Please log in to YouTube")

        except Exception as e:
            self._update_status(f"Error: {str(e)[:30]}...")
            self.root.after(0, lambda: messagebox.showerror(
                "Error",
                f"Failed to play video:\n{str(e)}"
            ))

        finally:
            self.root.after(0, self._reset_button)

    def _update_status(self, text):
        """Update status label from any thread."""
        self.root.after(0, lambda: self.status_label.config(text=text))

    def _reset_button(self):
        """Reset play button to initial state."""
        self.is_playing = False
        self.play_button.config(state=tk.NORMAL, bg="#FF0000")

    def run(self):
        """Start the application."""
        self.root.mainloop()

    def cleanup(self):
        """Clean up resources."""
        if self.player:
            self.player.close()


def main():
    """Main entry point."""
    app = YouTubeAutoplayApp()
    try:
        app.run()
    finally:
        app.cleanup()


if __name__ == "__main__":
    main()
