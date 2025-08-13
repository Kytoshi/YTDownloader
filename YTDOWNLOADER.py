import tkinter 
import customtkinter as ctk
from yt_dlp import YoutubeDL

# Functions
def startDownload():

    yt_dlp_link = link.get()
    if not yt_dlp_link.strip():
        print("Error: No link provided.")
        return

    try:
        ydl_opts = {
            'format': 'best',
            'outtmpl': '%(title)s.%(ext)s',
        }

        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([yt_dlp_link])
            print("Download completed successfully.")
    except Exception as e:
        print(f"Error: {e}")

# System Settings
ctk.set_appearance_mode("System")  # Modes: "system" (default), "dark", "light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (default), "green", "dark-blue"

# App Frame
app = ctk.CTk()
app.geometry("720x480")
app.title("YouTube Downloader")

# UI Elements
title = ctk.CTkLabel(app, text="Insert a Youtube Link")
title.pack(padx=20, pady=20)

# Input Field
url_var = ctk.StringVar()
link = ctk.CTkEntry(app, width=350, height=40, textvariable=url_var)
link.pack(padx=20, pady=10)

# Button
download = ctk.CTkButton(app, text="Download", command=startDownload)
download.pack(padx=20, pady=10)

# Run app
app.mainloop()
