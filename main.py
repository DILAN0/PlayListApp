import tkinter as tk
from tkinter import messagebox, filedialog, ttk
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List


# 1. DOMAIN LAYER

@dataclass
class Track:
    title: str
    artist: str
    duration: str

    def __str__(self):
        return f"{self.artist.upper()}  —  {self.title}"


class Playlist:
    def __init__(self, name: str = "Мой Плейлист"):
        self.name = name
        self.tracks: List[Track] = []

    def add_track(self, track: Track):
        if not track.title.strip() or not track.artist.strip():
            raise ValueError("Поля 'Артист' и 'Название' обязательны!")
        self.tracks.append(track)



# LOGIC LAYER (Strategies)


class SortStrategy(ABC):
    @abstractmethod
    def sort(self, tracks: List[Track]): pass


class SortByArtist(SortStrategy):
    def sort(self, tracks: List[Track]):
        return sorted(tracks, key=lambda x: x.artist.casefold())


class TextExport(ABC):
    @staticmethod
    def export(playlist, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"--- {playlist.name} ---\n")
            for t in playlist.tracks:
                f.write(f"{t} [{t.duration}]\n")



# PRESENTATION LAYER (Modern UI)


class ModernPlaylistApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Music Manager Pro")
        self.root.geometry("700x600")
        self.root.configure(bg="#f5f6f7")

        self.playlist = Playlist()
        self.style = ttk.Style()
        self._apply_styles()
        self._setup_ui()

    def _apply_styles(self):

        self.style.theme_use('clam')
        self.style.configure("TFrame", background="#f5f6f7")
        self.style.configure("TLabel", background="#f5f6f7", font=("Segoe UI", 10))
        self.style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"), foreground="#2c3e50")

        self.style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"), padding=6)
        self.style.map("Accent.TButton", background=[('active', '#2980b9')], foreground=[('active', 'white')])

    def _setup_ui(self):

        main_container = ttk.Frame(self.root, padding="20")
        main_container.pack(fill="both", expand=True)

        ttk.Label(main_container, text="🎵 Управление Плейлистом", style="Header.TLabel").pack(pady=(0, 20))

        input_card = ttk.LabelFrame(main_container, text=" Новый трек ", padding=15)
        input_card.pack(fill="x", pady=10)

        fields_frame = ttk.Frame(input_card)
        fields_frame.pack(fill="x")


        ttk.Label(fields_frame, text="Исполнитель").grid(row=0, column=0, sticky="w", padx=5)
        self.ent_artist = ttk.Entry(fields_frame, width=25)
        self.ent_artist.grid(row=1, column=0, padx=5, pady=5)


        ttk.Label(fields_frame, text="Название трека").grid(row=0, column=1, sticky="w", padx=5)
        self.ent_title = ttk.Entry(fields_frame, width=30)
        self.ent_title.grid(row=1, column=1, padx=5, pady=5)


        ttk.Label(fields_frame, text="Время").grid(row=0, column=2, sticky="w", padx=5)
        self.ent_dur = ttk.Entry(fields_frame, width=10)
        self.ent_dur.grid(row=1, column=2, padx=5, pady=5)


        btn_frame = ttk.Frame(main_container)
        btn_frame.pack(fill="x", pady=15)

        ttk.Button(btn_frame, text="➕ Добавить", style="Accent.TButton", command=self.add_track).pack(side="left",
                                                                                                      padx=5)
        ttk.Button(btn_frame, text="📉 Сортировать", command=self.sort_tracks).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="💾 Экспорт", command=self.export_playlist).pack(side="right", padx=5)

        columns = ("artist", "title", "duration")
        self.tree = ttk.Treeview(main_container, columns=columns, show="headings", height=12)

        self.tree.heading("artist", text="ИСПОЛНИТЕЛЬ")
        self.tree.heading("title", text="НАЗВАНИЕ")
        self.tree.heading("duration", text="ВРЕМЯ")

        self.tree.column("artist", width=200)
        self.tree.column("title", width=250)
        self.tree.column("duration", width=80, anchor="center")

        self.tree.pack(fill="both", expand=True, pady=10)

        scrollbar = ttk.Scrollbar(self.tree, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def add_track(self):
        try:
            new_track = Track(self.ent_title.get(), self.ent_artist.get(), self.ent_dur.get())
            self.playlist.add_track(new_track)
            self.refresh_table()
            self._clear_form()
        except ValueError as e:
            messagebox.showwarning("Внимание", str(e))

    def sort_tracks(self):
        self.playlist.tracks = SortByArtist().sort(self.playlist.tracks)
        self.refresh_table()

    def export_playlist(self):
        if not self.playlist.tracks:
            return messagebox.showwarning("Пусто", "Добавьте хотя бы один трек!")

        file_path = filedialog.asksaveasfilename(defaultextension=".txt")
        if file_path:
            TextExport.export(self.playlist, file_path)
            messagebox.showinfo("Успех", "Плейлист успешно сохранен!")

    def refresh_table(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for t in self.playlist.tracks:
            self.tree.insert("", tk.END, values=(t.artist.upper(), t.title, t.duration))

    def _clear_form(self):
        self.ent_artist.delete(0, tk.END)
        self.ent_title.delete(0, tk.END)
        self.ent_dur.setvar("")


if __name__ == "__main__":
    root = tk.Tk()

    app = ModernPlaylistApp(root)
    root.mainloop()
