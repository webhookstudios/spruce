"""The main menu every Spruce window shares: the Sedge theme picker and About Spruce."""
from gi.repository import Gio, Gtk

from .sedge import picker


def main_menu(app):
    """A main-menu button for a window's header bar. The theme choice is one for the whole app."""
    menu = Gio.Menu()
    menu.append('About Spruce', 'app.about')
    button = Gtk.MenuButton(icon_name='open-menu-symbolic', menu_model=menu, tooltip_text='Main menu')
    picker.add_to_menu(button, app.theme_store)
    return button
