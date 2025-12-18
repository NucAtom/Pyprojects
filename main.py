import tkinter as tk
from tkinter import filedialog, messagebox
import os

try:
    import pygame
    pygame.mixer.init()
    PYGAME = True
except:
    PYGAME = False

playlist = []
current_index = None

def add_song():
    file = filedialog.askopenfilename(title="Select song", filetypes=[("Audio", "*.mp3 *.wav"), ("All", "*")])
    if file:
        playlist.append(file)
        listbox.insert(tk.END, os.path.basename(file))

def remove_song():
    global current_index
    sel = listbox.curselection()
    if not sel:
        messagebox.showinfo("Info", "No song selected")
        return
    index = sel[0]
    listbox.delete(index)
    del playlist[index]
    current_index = None

def play_song():
    if not PYGAME:
        messagebox.showinfo("Playback", "Install pygame to enable playback (pip install pygame)")
        return

    sel = listbox.curselection()
    if not sel:
        messagebox.showinfo("Play", "No song selected")
        return

    index = sel[0]
    path = playlist[index]

    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def save_playlist():
    if not playlist:
        messagebox.showinfo("Info", "Playlist empty")
        return
    path = filedialog.asksaveasfilename(defaultextension='.txt')
    if path:
        with open(path, 'w') as f:
            for song in playlist:
                f.write(song + '')
        messagebox.showinfo("Saved", "Playlist saved")

root = tk.Tk()
root.title("Simple Playlist Manager")
root.geometry("400x330")

listbox = tk.Listbox(root)
listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

tk.Button(root, text="Add Song", command=add_song).pack(fill=tk.X, padx=10, pady=3)
tk.Button(root, text="Remove Song", command=remove_song).pack(fill=tk.X, padx=10, pady=3)
tk.Button(root, text="Play Song", command=play_song).pack(fill=tk.X, padx=10, pady=3)
tk.Button(root, text="Save Playlist", command=save_playlist).pack(fill=tk.X, padx=10, pady=3)

root.mainloop()