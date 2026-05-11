import pytest
import tkinter as tk
from main import ModernPlaylistApp, Track
@pytest.fixture
def app():
    root = tk.Tk()
    app = ModernPlaylistApp(root)
    yield app
    root.destroy()
def test_ui_add_track_flow(app):
    app.ent_artist.insert(0, "Queen")
    app.ent_title.insert(0, "Bohemian Rhapsody")
    app.ent_dur.insert(0, "6:00")
    app.add_track()
    assert len(app.playlist.tracks) == 1
    assert app.playlist.tracks[0].artist == "Queen"
    items = app.tree.get_children()
    assert len(items) == 1
    assert app.tree.item(items[0])['values'][0] == "QUEEN"
def test_ui_sort_flow(app):
    app.ent_artist.insert(0, "Zebra")
    app.ent_title.insert(0, "Song1")
    app.add_track()
    app.ent_artist.insert(0, "Alpha")
    app.ent_title.insert(0, "Song2")
    app.add_track()
    app.sort_tracks()
    first_item_id = app.tree.get_children()[0]
    assert app.tree.item(first_item_id)['values'][0] == "ALPHA"
def test_ui_clear_form(app):
    app.ent_artist.insert(0, "Test")
    app.ent_title.insert(0, "Test")
    app._clear_form()
    assert app.ent_artist.get() == ""
    assert app.ent_title.get() == ""
