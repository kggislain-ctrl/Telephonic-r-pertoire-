import os
import sys
import traceback

if sys.platform == "win32":
    # Réglages du PC : à placer avant les autres imports de Kivy
    if getattr(sys, "frozen", False):
        os.environ["KIVY_NO_CONSOLELOG"] = "1"
    os.environ["KIVY_NO_ARGS"] = "1"
    from kivy.config import Config
    Config.set("graphics", "width", "420")
    Config.set("graphics", "height", "680")
    Config.set("input", "mouse", "mouse,multitouch_on_demand")
    if getattr(sys, "frozen", False):
        from kivy.resources import resource_add_path
        resource_add_path(sys._MEIPASS)

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView


def ecran_erreur(texte):
    sv = ScrollView()
    lab = Label(text=texte, size_hint_y=None, color=(1, .3, .3, 1),
                halign="left", valign="top", font_size="12sp")
    lab.bind(width=lambda i, w: setattr(i, "text_size", (w, None)))
    lab.bind(texture_size=lambda i, s: setattr(i, "height", s[1]))
    sv.add_widget(lab)
    return sv


try:
    import appli

    class Lanceur(appli.RegistreApp):
        def build(self):
            try:
                return super().build()
            except Exception:
                return ecran_erreur(traceback.format_exc())

        def rafraichir(self, *a, **k):
            try:
                super().rafraichir(*a, **k)
            except Exception:
                from kivy.core.window import Window
                Window.remove_widget(self.root)
                self.root = ecran_erreur(traceback.format_exc())
                Window.add_widget(self.root)

except Exception:
    _t = traceback.format_exc()

    class Lanceur(App):
        def build(self):
            return ecran_erreur(_t)

Lanceur().run()
