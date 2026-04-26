import tkinter as tk
from tkinter import messagebox, filedialog
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List

# DOMAIN LAYER (Сущности)

@dataclass
class Track:

    title: str
    artist: str
    duration: str

    def __str__(self):
        return f"{self.artist.upper()} — {self.title} [{self.duration}]"


class Playlist:

    def __init__(self, name: str = "Новый плейлист"):
        self.name = name
        self.tracks: List[Track] = []

    def add_track(self, track: Track):
        if not track.title or not track.artist:
            raise ValueError("Название и артист не могут быть пустыми")
        self.tracks.append(track)



#LOGIC LAYER (Паттерн Стратегия)

class SortStrategy(ABC):
    @abstractmethod
    def sort(self, tracks: List[Track]) -> List[Track]:
        pass


class SortByArtist(SortStrategy):
    def sort(self, tracks: List[Track]) -> List[Track]:
        return sorted(tracks, key=lambda x: x.artist.casefold())


class ExportStrategy(ABC):
    @abstractmethod
    def export(self, playlist: Playlist, path: str):
        pass


class TextExport(ExportStrategy):
    def export(self, playlist: Playlist, path: str):
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"ОТЧЕТ ПО ПЛЕЙЛИСТУ: {playlist.name}\n" + "=" * 30 + "\n")
            for idx, track in enumerate(playlist.tracks, 1):
                f.write(f"{idx}. {track}\n")


class PlaylistApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Advanced Playlist Manager v1.0")
        self.window.geometry("600x550")
        self.playlist = Playlist()

        self._setup_ui()

    def _setup_ui(self):
        input_frame = tk.LabelFrame(self.window, text=" Добавление нового трека ", padx=10, pady=10)
        input_frame.pack(fill="x", padx=20, pady=10)

        # Поля ввода
        tk.Label(input_frame, text="Исполнитель:").grid(row=0, column=0, sticky="e")
        self.entry_artist = tk.Entry(input_frame, width=30)
        self.entry_artist.grid(row=0, column=1, pady=5)

        tk.Label(input_frame, text="Название:").grid(row=1, column=0, sticky="e")
        self.entry_title = tk.Entry(input_frame, width=30)
        self.entry_title.grid(row=1, column=1, pady=5)

        tk.Label(input_frame, text="Длительность:").grid(row=2, column=0, sticky="e")
        self.entry_dur = tk.Entry(input_frame, width=15)
        self.entry_dur.grid(row=2, column=1, sticky="w", pady=5)

        # Кнопки управления
        ctrl_frame = tk.Frame(self.window)
        ctrl_frame.pack(pady=10)

        tk.Button(ctrl_frame, text="➕ Добавить", command=self.handle_add, width=12, bg="#d4edda").pack(side="left",
                                                                                                       padx=5)
        tk.Button(ctrl_frame, text="AZ Сортировать", command=self.handle_sort, width=12).pack(side="left", padx=5)
        tk.Button(ctrl_frame, text="💾 Экспорт", command=self.handle_export, width=12, bg="#fff3cd").pack(side="left",
                                                                                                          padx=5)

        # Список отображения
        self.lb_display = tk.Listbox(self.window, font=("Courier", 10), width=70, height=15)
        self.lb_display.pack(padx=20, pady=10)

    def handle_add(self):
        try:
            track = Track(self.entry_title.get(), self.entry_artist.get(), self.entry_dur.get())
            self.playlist.add_track(track)
            self.update_list_view()
            self._clear_entries()
        except ValueError as e:
            messagebox.showerror("Ошибка валидации", str(e))

    def handle_sort(self):
        strategy = SortByArtist()
        self.playlist.tracks = strategy.sort(self.playlist.tracks)
        self.update_list_view()

    def handle_export(self):
        if not self.playlist.tracks:
            return messagebox.showwarning("Внимание", "Плейлист пуст!")

        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if path:
            TextExport().export(self.playlist, path)
            messagebox.showinfo("Готово", f"Плейлист успешно сохранен в:\n{path}")

    def update_list_view(self):
        self.lb_display.delete(0, tk.END)
        for t in self.playlist.tracks:
            self.lb_display.insert(tk.END, str(t))

    def _clear_entries(self):
        self.entry_artist.delete(0, tk.END)
        self.entry_title.delete(0, tk.END)
        self.entry_dur.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = PlaylistApp(root)
    root.mainloop()
