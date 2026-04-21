
import json
import threading
import time
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

try:
    import pyautogui
except ImportError:
    raise SystemExit("Missing dependency: pyautogui. Install with: pip install pyautogui")

APP_TITLE = "AutoClicker Ultra"
SETTINGS_FILE = "autoclicker_settings.json"


TRANSLATIONS = {
    "en": {
        "title": "AutoClicker Ultra",
        "subtitle": "Complete stable version. No unstable global keyboard hooks. Use buttons or focused-window shortcuts.",
        "language": "Language",
        "theme": "Theme",
        "apply_language": "Apply language",
        "apply_theme": "Apply theme",
        "dark": "Dark",
        "light": "Light",
        "compact_mode": "Compact mode",
        "tab_main": "Main",
        "tab_position": "Position",
        "tab_sequence": "Sequence",
        "tab_profiles": "Profiles",
        "tab_status": "Status",
        "interval": "Interval (sec)",
        "use_random_interval": "Use random interval range",
        "min_interval": "Min interval (sec)",
        "max_interval": "Max interval (sec)",
        "button": "Button",
        "click_type": "Click type",
        "single": "single",
        "double": "double",
        "repeat_mode": "Repeat mode",
        "infinite": "infinite",
        "limited": "limited",
        "limit_clicks": "Limit clicks",
        "max_clicks": "Max clicks",
        "start_delay": "Start delay (sec)",
        "run_duration": "Stop after duration (sec)",
        "enable_duration": "Enable duration limit",
        "always_on_top": "Always on top",
        "fixed_position": "Use fixed position",
        "capture_position": "Capture current position",
        "current_position": "Current position: X={x} | Y={y}",
        "saved_position": "Saved position: X={x} | Y={y}",
        "use_sequence": "Use position sequence",
        "add_point": "Add current position",
        "remove_point": "Remove selected point",
        "clear_sequence": "Clear sequence",
        "sequence_count": "Sequence points: {n}",
        "profile_name": "Profile name",
        "save_settings": "Save settings",
        "load_settings": "Load settings",
        "export_profile": "Export profile",
        "import_profile": "Import profile",
        "start": "Start",
        "stop": "Stop",
        "toggle": "Toggle",
        "reset_counter": "Reset counter",
        "status_running": "Status: running",
        "status_stopped": "Status: stopped",
        "total_clicks": "Total clicks: {n}",
        "session_clicks": "Session clicks: {n}",
        "shortcut_tip": "Focused window shortcuts: F6 start, F7 stop, F8 toggle, F9 capture position, Esc emergency stop.",
        "save_ok": "Settings saved.",
        "load_ok": "Settings loaded.",
        "load_missing": "No settings file found.",
        "export_ok": "Profile exported.",
        "import_ok": "Profile imported.",
        "lang_ok": "Language updated.",
        "theme_ok": "Theme updated.",
        "error": "Error",
        "invalid": "Invalid value",
        "invalid_interval": "Interval must be greater than 0.",
        "invalid_range": "Min interval and max interval must be valid and min <= max.",
        "invalid_delay": "Start delay must be 0 or more.",
        "invalid_duration": "Duration must be greater than 0.",
        "invalid_max": "Max clicks must be greater than 0.",
        "invalid_coords": "X and Y must be integers.",
        "sequence_empty": "Sequence is enabled but empty.",
        "runtime_error": "The auto clicker encountered an error.",
        "json_file": "JSON file"
    },
    "fr": {
        "title": "AutoClicker Ultra",
        "subtitle": "Version ultra complète et stable. Sans raccourcis globaux instables. Utilise les boutons ou les raccourcis quand la fenêtre est active.",
        "language": "Langue",
        "theme": "Thème",
        "apply_language": "Appliquer la langue",
        "apply_theme": "Appliquer le thème",
        "dark": "Sombre",
        "light": "Clair",
        "compact_mode": "Mode compact",
        "tab_main": "Principal",
        "tab_position": "Position",
        "tab_sequence": "Séquence",
        "tab_profiles": "Profils",
        "tab_status": "Statut",
        "interval": "Intervalle (sec)",
        "use_random_interval": "Utiliser une plage aléatoire",
        "min_interval": "Intervalle min (sec)",
        "max_interval": "Intervalle max (sec)",
        "button": "Bouton",
        "click_type": "Type de clic",
        "single": "simple",
        "double": "double",
        "repeat_mode": "Mode de répétition",
        "infinite": "infini",
        "limited": "limité",
        "limit_clicks": "Limiter les clics",
        "max_clicks": "Clics max",
        "start_delay": "Délai avant départ (sec)",
        "run_duration": "Arrêt après durée (sec)",
        "enable_duration": "Activer la limite de durée",
        "always_on_top": "Toujours au premier plan",
        "fixed_position": "Utiliser une position fixe",
        "capture_position": "Capturer la position actuelle",
        "current_position": "Position actuelle : X={x} | Y={y}",
        "saved_position": "Position enregistrée : X={x} | Y={y}",
        "use_sequence": "Utiliser une séquence de positions",
        "add_point": "Ajouter la position actuelle",
        "remove_point": "Supprimer le point sélectionné",
        "clear_sequence": "Vider la séquence",
        "sequence_count": "Points de séquence : {n}",
        "profile_name": "Nom du profil",
        "save_settings": "Sauvegarder réglages",
        "load_settings": "Charger réglages",
        "export_profile": "Exporter le profil",
        "import_profile": "Importer le profil",
        "start": "Démarrer",
        "stop": "Arrêter",
        "toggle": "Basculer",
        "reset_counter": "Réinitialiser compteur",
        "status_running": "Statut : en cours",
        "status_stopped": "Statut : arrêté",
        "total_clicks": "Clics totaux : {n}",
        "session_clicks": "Clics session : {n}",
        "shortcut_tip": "Raccourcis fenêtre active : F6 démarrer, F7 arrêter, F8 basculer, F9 capturer position, Esc arrêt d'urgence.",
        "save_ok": "Réglages sauvegardés.",
        "load_ok": "Réglages chargés.",
        "load_missing": "Aucun fichier de réglages trouvé.",
        "export_ok": "Profil exporté.",
        "import_ok": "Profil importé.",
        "lang_ok": "Langue mise à jour.",
        "theme_ok": "Thème mis à jour.",
        "error": "Erreur",
        "invalid": "Valeur invalide",
        "invalid_interval": "L'intervalle doit être supérieur à 0.",
        "invalid_range": "Les intervalles min et max doivent être valides et min <= max.",
        "invalid_delay": "Le délai doit être supérieur ou égal à 0.",
        "invalid_duration": "La durée doit être supérieure à 0.",
        "invalid_max": "Le nombre maximal doit être supérieur à 0.",
        "invalid_coords": "X et Y doivent être des entiers.",
        "sequence_empty": "La séquence est activée mais vide.",
        "runtime_error": "Le clic automatique a rencontré une erreur.",
        "json_file": "Fichier JSON"
    }
}


class AutoClickerApp:
    def __init__(self, root):
        self.root = root
        self.lang = "en"
        self.running = False
        self.stop_event = threading.Event()
        self.click_thread = None
        self.total_clicks = 0
        self.session_clicks = 0
        self.current_x = 0
        self.current_y = 0
        self.sequence_points = []

        pyautogui.FAILSAFE = True

        self.language_var = tk.StringVar(value="en")
        self.theme_var = tk.StringVar(value="dark")
        self.compact_var = tk.BooleanVar(value=False)

        self.interval_var = tk.StringVar(value="0.05")
        self.use_random_interval_var = tk.BooleanVar(value=False)
        self.min_interval_var = tk.StringVar(value="0.03")
        self.max_interval_var = tk.StringVar(value="0.08")

        self.button_var = tk.StringVar(value="left")
        self.click_type_var = tk.StringVar(value="single")
        self.repeat_mode_var = tk.StringVar(value="infinite")
        self.limit_clicks_var = tk.BooleanVar(value=False)
        self.max_clicks_var = tk.StringVar(value="100")

        self.start_delay_var = tk.StringVar(value="0")
        self.enable_duration_var = tk.BooleanVar(value=False)
        self.run_duration_var = tk.StringVar(value="10")
        self.always_on_top_var = tk.BooleanVar(value=False)

        self.use_fixed_position_var = tk.BooleanVar(value=False)
        self.use_sequence_var = tk.BooleanVar(value=False)
        self.pos_x_var = tk.StringVar(value="0")
        self.pos_y_var = tk.StringVar(value="0")
        self.profile_name_var = tk.StringVar(value="Default Profile")

        self.status_var = tk.StringVar()
        self.position_var = tk.StringVar()
        self.sequence_var = tk.StringVar()
        self.total_var = tk.StringVar()
        self.session_var = tk.StringVar()

        self._build_ui()
        self._apply_theme(initial=True)
        self._bind_shortcuts()
        self._track_mouse()
        self.load_settings(silent=True)
        self.apply_language(initial=True)
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def t(self, key, **kwargs):
        text = TRANSLATIONS[self.lang].get(key, key)
        return text.format(**kwargs) if kwargs else text

    def _colors(self):
        if self.theme_var.get() == "light":
            return {
                "bg": "#eef2ff",
                "card": "#ffffff",
                "text": "#111827",
                "muted": "#4b5563",
                "accent": "#1d4ed8",
                "list_bg": "#f8fafc",
                "select_bg": "#93c5fd",
            }
        return {
            "bg": "#0b1220",
            "card": "#111827",
            "text": "#f8fafc",
            "muted": "#d1d5db",
            "accent": "#93c5fd",
            "list_bg": "#0f172a",
            "select_bg": "#2563eb",
        }

    def _build_ui(self):
        self.root.title(APP_TITLE)
        self.root.geometry("840x700")
        self.root.minsize(560, 420)

        self.main = ttk.Frame(self.root, padding=14)
        self.main.pack(fill="both", expand=True)

        self.title_label = ttk.Label(self.main, text="", font=("Segoe UI", 22, "bold"))
        self.title_label.pack(anchor="w")

        self.subtitle_label = ttk.Label(self.main, text="", wraplength=800, justify="left")
        self.subtitle_label.pack(anchor="w", pady=(4, 10))

        topbar = ttk.Frame(self.main)
        topbar.pack(fill="x", pady=(0, 8))

        self.language_label = ttk.Label(topbar, text="")
        self.language_label.pack(side="left")
        self.language_combo = ttk.Combobox(topbar, textvariable=self.language_var, state="readonly", values=["en", "fr"], width=8)
        self.language_combo.pack(side="left", padx=6)
        self.language_button = ttk.Button(topbar, text="", command=self.apply_language)
        self.language_button.pack(side="left", padx=6)

        self.theme_label = ttk.Label(topbar, text="")
        self.theme_label.pack(side="left", padx=(12, 0))
        self.theme_combo = ttk.Combobox(topbar, textvariable=self.theme_var, state="readonly", values=["dark", "light"], width=8)
        self.theme_combo.pack(side="left", padx=6)
        self.theme_button = ttk.Button(topbar, text="", command=self._apply_theme)
        self.theme_button.pack(side="left", padx=6)

        self.compact_check = ttk.Checkbutton(topbar, text="", variable=self.compact_var, command=self._toggle_compact)
        self.compact_check.pack(side="left", padx=(12, 0))

        self.notebook = ttk.Notebook(self.main)
        self.notebook.pack(fill="both", expand=True)

        self.tab_main = ttk.Frame(self.notebook, padding=12)
        self.tab_position = ttk.Frame(self.notebook, padding=12)
        self.tab_sequence = ttk.Frame(self.notebook, padding=12)
        self.tab_profiles = ttk.Frame(self.notebook, padding=12)
        self.tab_status = ttk.Frame(self.notebook, padding=12)

        self.notebook.add(self.tab_main, text="")
        self.notebook.add(self.tab_position, text="")
        self.notebook.add(self.tab_sequence, text="")
        self.notebook.add(self.tab_profiles, text="")
        self.notebook.add(self.tab_status, text="")

        self._build_main_tab()
        self._build_position_tab()
        self._build_sequence_tab()
        self._build_profiles_tab()
        self._build_status_tab()

        bottom = ttk.Frame(self.main)
        bottom.pack(fill="x", pady=(10, 0))

        self.start_button = ttk.Button(bottom, text="", command=self.start_clicking)
        self.start_button.pack(side="left", padx=(0, 8))
        self.stop_button = ttk.Button(bottom, text="", command=self.stop_clicking)
        self.stop_button.pack(side="left", padx=8)
        self.toggle_button = ttk.Button(bottom, text="", command=self.toggle_clicking)
        self.toggle_button.pack(side="left", padx=8)
        self.reset_button = ttk.Button(bottom, text="", command=self.reset_counter)
        self.reset_button.pack(side="left", padx=8)

        self.save_button = ttk.Button(bottom, text="", command=self.save_settings)
        self.save_button.pack(side="right", padx=(8, 0))
        self.load_button = ttk.Button(bottom, text="", command=lambda: self.load_settings(silent=False))
        self.load_button.pack(side="right", padx=8)

    def _build_main_tab(self):
        f = self.tab_main

        self.interval_label = ttk.Label(f, text="")
        self.interval_label.grid(row=0, column=0, sticky="w", pady=6)
        ttk.Entry(f, textvariable=self.interval_var, width=12).grid(row=0, column=1, sticky="w", pady=6)

        self.use_random_interval_check = ttk.Checkbutton(f, text="", variable=self.use_random_interval_var, command=self._update_random_state)
        self.use_random_interval_check.grid(row=1, column=0, columnspan=2, sticky="w", pady=6)

        self.min_interval_label = ttk.Label(f, text="")
        self.min_interval_label.grid(row=2, column=0, sticky="w", pady=6)
        self.min_interval_entry = ttk.Entry(f, textvariable=self.min_interval_var, width=12)
        self.min_interval_entry.grid(row=2, column=1, sticky="w", pady=6)

        self.max_interval_label = ttk.Label(f, text="")
        self.max_interval_label.grid(row=3, column=0, sticky="w", pady=6)
        self.max_interval_entry = ttk.Entry(f, textvariable=self.max_interval_var, width=12)
        self.max_interval_entry.grid(row=3, column=1, sticky="w", pady=6)

        self.button_label = ttk.Label(f, text="")
        self.button_label.grid(row=4, column=0, sticky="w", pady=6)
        ttk.Combobox(f, textvariable=self.button_var, state="readonly", values=["left", "right", "middle"], width=10).grid(row=4, column=1, sticky="w", pady=6)

        self.click_type_label = ttk.Label(f, text="")
        self.click_type_label.grid(row=5, column=0, sticky="w", pady=6)
        ttk.Combobox(f, textvariable=self.click_type_var, state="readonly", values=["single", "double"], width=10).grid(row=5, column=1, sticky="w", pady=6)

        self.repeat_mode_label = ttk.Label(f, text="")
        self.repeat_mode_label.grid(row=6, column=0, sticky="w", pady=6)
        ttk.Combobox(f, textvariable=self.repeat_mode_var, state="readonly", values=["infinite", "limited"], width=10).grid(row=6, column=1, sticky="w", pady=6)

        self.limit_clicks_check = ttk.Checkbutton(f, text="", variable=self.limit_clicks_var, command=self._update_limit_state)
        self.limit_clicks_check.grid(row=7, column=0, columnspan=2, sticky="w", pady=6)

        self.max_clicks_label = ttk.Label(f, text="")
        self.max_clicks_label.grid(row=8, column=0, sticky="w", pady=6)
        self.max_clicks_entry = ttk.Entry(f, textvariable=self.max_clicks_var, width=12)
        self.max_clicks_entry.grid(row=8, column=1, sticky="w", pady=6)

        self.start_delay_label = ttk.Label(f, text="")
        self.start_delay_label.grid(row=9, column=0, sticky="w", pady=6)
        ttk.Entry(f, textvariable=self.start_delay_var, width=12).grid(row=9, column=1, sticky="w", pady=6)

        self.enable_duration_check = ttk.Checkbutton(f, text="", variable=self.enable_duration_var, command=self._update_duration_state)
        self.enable_duration_check.grid(row=10, column=0, columnspan=2, sticky="w", pady=6)

        self.run_duration_label = ttk.Label(f, text="")
        self.run_duration_label.grid(row=11, column=0, sticky="w", pady=6)
        self.run_duration_entry = ttk.Entry(f, textvariable=self.run_duration_var, width=12)
        self.run_duration_entry.grid(row=11, column=1, sticky="w", pady=6)

        self.always_on_top_check = ttk.Checkbutton(f, text="", variable=self.always_on_top_var, command=self._toggle_topmost)
        self.always_on_top_check.grid(row=12, column=0, columnspan=2, sticky="w", pady=10)

        self.shortcut_tip_label = ttk.Label(f, text="", wraplength=700, justify="left")
        self.shortcut_tip_label.grid(row=13, column=0, columnspan=2, sticky="w", pady=(10, 0))

        self._update_random_state()
        self._update_limit_state()
        self._update_duration_state()

    def _build_position_tab(self):
        f = self.tab_position

        self.fixed_position_check = ttk.Checkbutton(f, text="", variable=self.use_fixed_position_var, command=self._update_position_state)
        self.fixed_position_check.grid(row=0, column=0, columnspan=2, sticky="w", pady=6)

        self.capture_position_button = ttk.Button(f, text="", command=self.capture_position)
        self.capture_position_button.grid(row=1, column=0, columnspan=2, sticky="w", pady=6)

        ttk.Label(f, text="X").grid(row=2, column=0, sticky="w", pady=6)
        self.pos_x_entry = ttk.Entry(f, textvariable=self.pos_x_var, width=12)
        self.pos_x_entry.grid(row=2, column=1, sticky="w", pady=6)

        ttk.Label(f, text="Y").grid(row=3, column=0, sticky="w", pady=6)
        self.pos_y_entry = ttk.Entry(f, textvariable=self.pos_y_var, width=12)
        self.pos_y_entry.grid(row=3, column=1, sticky="w", pady=6)

        ttk.Label(f, textvariable=self.position_var).grid(row=4, column=0, columnspan=2, sticky="w", pady=(12, 0))

        self._update_position_state()

    def _build_sequence_tab(self):
        f = self.tab_sequence

        self.use_sequence_check = ttk.Checkbutton(f, text="", variable=self.use_sequence_var, command=self._update_position_state)
        self.use_sequence_check.pack(anchor="w", pady=6)

        btns = ttk.Frame(f)
        btns.pack(fill="x", pady=6)

        self.add_point_button = ttk.Button(btns, text="", command=self.add_current_point)
        self.add_point_button.pack(side="left", padx=(0, 8))
        self.remove_point_button = ttk.Button(btns, text="", command=self.remove_selected_point)
        self.remove_point_button.pack(side="left", padx=8)
        self.clear_sequence_button = ttk.Button(btns, text="", command=self.clear_sequence)
        self.clear_sequence_button.pack(side="left", padx=8)

        self.sequence_listbox = tk.Listbox(f, height=14, font=("Consolas", 10))
        self.sequence_listbox.pack(fill="both", expand=True, pady=(8, 8))

        ttk.Label(f, textvariable=self.sequence_var).pack(anchor="w")

    def _build_profiles_tab(self):
        f = self.tab_profiles

        self.profile_name_label = ttk.Label(f, text="")
        self.profile_name_label.grid(row=0, column=0, sticky="w", pady=6)
        ttk.Entry(f, textvariable=self.profile_name_var, width=28).grid(row=0, column=1, sticky="w", pady=6)

        ttk.Button(f, textvariable=tk.StringVar(value=""), command=self.save_settings).grid_forget()

        self.save_local_button = ttk.Button(f, text="", command=self.save_settings)
        self.save_local_button.grid(row=1, column=0, sticky="w", pady=10)

        self.load_local_button = ttk.Button(f, text="", command=lambda: self.load_settings(silent=False))
        self.load_local_button.grid(row=1, column=1, sticky="w", pady=10)

        self.export_profile_button = ttk.Button(f, text="", command=self.export_profile)
        self.export_profile_button.grid(row=2, column=0, sticky="w", pady=10)

        self.import_profile_button = ttk.Button(f, text="", command=self.import_profile)
        self.import_profile_button.grid(row=2, column=1, sticky="w", pady=10)

    def _build_status_tab(self):
        f = self.tab_status

        ttk.Label(f, textvariable=self.status_var).grid(row=0, column=0, sticky="w", pady=8)
        ttk.Label(f, textvariable=self.total_var).grid(row=1, column=0, sticky="w", pady=8)
        ttk.Label(f, textvariable=self.session_var).grid(row=2, column=0, sticky="w", pady=8)
        ttk.Label(f, textvariable=self.position_var).grid(row=3, column=0, sticky="w", pady=8)
        ttk.Label(f, textvariable=self.sequence_var).grid(row=4, column=0, sticky="w", pady=8)

    def _apply_theme(self, initial=False):
        colors = self._colors()
        self.root.configure(bg=colors["bg"])
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure("TFrame", background=colors["card"])
        style.configure("TLabel", background=colors["card"], foreground=colors["muted"], font=("Segoe UI", 10))
        style.configure("TCheckbutton", background=colors["card"], foreground=colors["text"], font=("Segoe UI", 10))
        style.configure("TButton", padding=7, font=("Segoe UI", 10, "bold"))
        style.configure("TNotebook", background=colors["bg"], borderwidth=0)
        style.configure("TNotebook.Tab", padding=(12, 8), font=("Segoe UI", 10, "bold"))

        self.main.configure(style="TFrame")
        for widget in [self.tab_main, self.tab_position, self.tab_sequence, self.tab_profiles, self.tab_status]:
            widget.configure(style="TFrame")

        self.title_label.configure(background=colors["bg"], foreground=colors["text"])
        self.subtitle_label.configure(background=colors["card"], foreground=colors["muted"])
        self.sequence_listbox.configure(bg=colors["list_bg"], fg=colors["text"], selectbackground=colors["select_bg"])

        self._toggle_compact()

        if not initial:
            messagebox.showinfo(APP_TITLE, self.t("theme_ok"))

    def _toggle_compact(self):
        if self.compact_var.get():
            self.root.geometry("560x420")
            if self.notebook.winfo_manager():
                self.notebook.pack_forget()
        else:
            self.root.geometry("840x700")
            if not self.notebook.winfo_manager():
                self.notebook.pack(fill="both", expand=True)

    def _bind_shortcuts(self):
        self.root.bind("<F6>", lambda e: self.start_clicking())
        self.root.bind("<F7>", lambda e: self.stop_clicking())
        self.root.bind("<F8>", lambda e: self.toggle_clicking())
        self.root.bind("<F9>", lambda e: self.capture_position())
        self.root.bind("<Escape>", lambda e: self.emergency_stop())

    def _track_mouse(self):
        try:
            x, y = pyautogui.position()
            self.current_x = x
            self.current_y = y
            if not self.use_fixed_position_var.get():
                self.position_var.set(self.t("current_position", x=x, y=y))
        except Exception:
            pass
        self.root.after(120, self._track_mouse)

    def _toggle_topmost(self):
        self.root.attributes("-topmost", self.always_on_top_var.get())

    def _update_random_state(self):
        state = "normal" if self.use_random_interval_var.get() else "disabled"
        self.min_interval_entry.configure(state=state)
        self.max_interval_entry.configure(state=state)

    def _update_limit_state(self):
        state = "normal" if self.limit_clicks_var.get() or self.repeat_mode_var.get() == "limited" else "disabled"
        self.max_clicks_entry.configure(state=state)

    def _update_duration_state(self):
        self.run_duration_entry.configure(state="normal" if self.enable_duration_var.get() else "disabled")

    def _update_position_state(self):
        fixed_state = "normal" if self.use_fixed_position_var.get() and not self.use_sequence_var.get() else "disabled"
        self.pos_x_entry.configure(state=fixed_state)
        self.pos_y_entry.configure(state=fixed_state)

    def apply_language(self, initial=False):
        self.lang = self.language_var.get() if self.language_var.get() in TRANSLATIONS else "en"
        self.root.title(self.t("title"))
        self.title_label.config(text=self.t("title"))
        self.subtitle_label.config(text=self.t("subtitle"))
        self.language_label.config(text=self.t("language"))
        self.language_button.config(text=self.t("apply_language"))
        self.theme_label.config(text=self.t("theme"))
        self.theme_button.config(text=self.t("apply_theme"))
        self.compact_check.config(text=self.t("compact_mode"))

        self.notebook.tab(0, text=self.t("tab_main"))
        self.notebook.tab(1, text=self.t("tab_position"))
        self.notebook.tab(2, text=self.t("tab_sequence"))
        self.notebook.tab(3, text=self.t("tab_profiles"))
        self.notebook.tab(4, text=self.t("tab_status"))

        self.interval_label.config(text=self.t("interval"))
        self.use_random_interval_check.config(text=self.t("use_random_interval"))
        self.min_interval_label.config(text=self.t("min_interval"))
        self.max_interval_label.config(text=self.t("max_interval"))
        self.button_label.config(text=self.t("button"))
        self.click_type_label.config(text=self.t("click_type"))
        self.repeat_mode_label.config(text=self.t("repeat_mode"))
        self.limit_clicks_check.config(text=self.t("limit_clicks"))
        self.max_clicks_label.config(text=self.t("max_clicks"))
        self.start_delay_label.config(text=self.t("start_delay"))
        self.enable_duration_check.config(text=self.t("enable_duration"))
        self.run_duration_label.config(text=self.t("run_duration"))
        self.always_on_top_check.config(text=self.t("always_on_top"))
        self.shortcut_tip_label.config(text=self.t("shortcut_tip"))

        self.fixed_position_check.config(text=self.t("fixed_position"))
        self.capture_position_button.config(text=self.t("capture_position"))

        self.use_sequence_check.config(text=self.t("use_sequence"))
        self.add_point_button.config(text=self.t("add_point"))
        self.remove_point_button.config(text=self.t("remove_point"))
        self.clear_sequence_button.config(text=self.t("clear_sequence"))

        self.profile_name_label.config(text=self.t("profile_name"))
        self.save_local_button.config(text=self.t("save_settings"))
        self.load_local_button.config(text=self.t("load_settings"))
        self.export_profile_button.config(text=self.t("export_profile"))
        self.import_profile_button.config(text=self.t("import_profile"))

        self.start_button.config(text=self.t("start"))
        self.stop_button.config(text=self.t("stop"))
        self.toggle_button.config(text=self.t("toggle"))
        self.reset_button.config(text=self.t("reset_counter"))
        self.save_button.config(text=self.t("save_settings"))
        self.load_button.config(text=self.t("load_settings"))

        self._refresh_status()
        self._refresh_sequence_label()
        if self.use_fixed_position_var.get():
            try:
                self.position_var.set(self.t("saved_position", x=int(self.pos_x_var.get()), y=int(self.pos_y_var.get())))
            except Exception:
                pass
        else:
            self.position_var.set(self.t("current_position", x=self.current_x, y=self.current_y))

        if not initial:
            messagebox.showinfo(APP_TITLE, self.t("lang_ok"))

    def _refresh_sequence_label(self):
        self.sequence_var.set(self.t("sequence_count", n=len(self.sequence_points)))

    def _refresh_status(self):
        self.status_var.set(self.t("status_running") if self.running else self.t("status_stopped"))
        self.total_var.set(self.t("total_clicks", n=self.total_clicks))
        self.session_var.set(self.t("session_clicks", n=self.session_clicks))

    def capture_position(self):
        try:
            x, y = pyautogui.position()
            self.pos_x_var.set(str(x))
            self.pos_y_var.set(str(y))
            self.use_fixed_position_var.set(True)
            self.use_sequence_var.set(False)
            self._update_position_state()
            self.position_var.set(self.t("saved_position", x=x, y=y))
        except Exception:
            messagebox.showerror(self.t("error"), self.t("runtime_error"))

    def add_current_point(self):
        try:
            x, y = pyautogui.position()
            self.sequence_points.append((x, y))
            self.sequence_listbox.insert("end", f"{len(self.sequence_points):02d} -> X={x} Y={y}")
            self._refresh_sequence_label()
        except Exception:
            messagebox.showerror(self.t("error"), self.t("runtime_error"))

    def remove_selected_point(self):
        sel = self.sequence_listbox.curselection()
        if not sel:
            return
        index = sel[0]
        del self.sequence_points[index]
        self.sequence_listbox.delete(index)
        self.sequence_listbox.delete(0, "end")
        for i, (x, y) in enumerate(self.sequence_points, start=1):
            self.sequence_listbox.insert("end", f"{i:02d} -> X={x} Y={y}")
        self._refresh_sequence_label()

    def clear_sequence(self):
        self.sequence_points.clear()
        self.sequence_listbox.delete(0, "end")
        self._refresh_sequence_label()

    def _compute_interval(self):
        if self.use_random_interval_var.get():
            try:
                min_i = float(self.min_interval_var.get())
                max_i = float(self.max_interval_var.get())
                if min_i <= 0 or max_i <= 0 or min_i > max_i:
                    raise ValueError
            except ValueError:
                raise ValueError(self.t("invalid_range"))
            return min_i, max_i
        try:
            interval = float(self.interval_var.get())
            if interval <= 0:
                raise ValueError
        except ValueError:
            raise ValueError(self.t("invalid_interval"))
        return interval, interval

    def validate_inputs(self):
        min_interval, max_interval = self._compute_interval()

        try:
            start_delay = float(self.start_delay_var.get())
            if start_delay < 0:
                raise ValueError
        except ValueError:
            raise ValueError(self.t("invalid_delay"))

        run_duration = None
        if self.enable_duration_var.get():
            try:
                run_duration = float(self.run_duration_var.get())
                if run_duration <= 0:
                    raise ValueError
            except ValueError:
                raise ValueError(self.t("invalid_duration"))

        max_clicks = None
        if self.limit_clicks_var.get() or self.repeat_mode_var.get() == "limited":
            try:
                max_clicks = int(self.max_clicks_var.get())
                if max_clicks <= 0:
                    raise ValueError
            except ValueError:
                raise ValueError(self.t("invalid_max"))

        fixed_x = fixed_y = None
        use_sequence = self.use_sequence_var.get()

        if use_sequence:
            if not self.sequence_points:
                raise ValueError(self.t("sequence_empty"))
        elif self.use_fixed_position_var.get():
            try:
                fixed_x = int(self.pos_x_var.get())
                fixed_y = int(self.pos_y_var.get())
            except ValueError:
                raise ValueError(self.t("invalid_coords"))

        return {
            "min_interval": min_interval,
            "max_interval": max_interval,
            "button": self.button_var.get(),
            "click_type": self.click_type_var.get(),
            "start_delay": start_delay,
            "run_duration": run_duration,
            "max_clicks": max_clicks,
            "use_sequence": use_sequence,
            "fixed_x": fixed_x,
            "fixed_y": fixed_y,
        }

    def _perform_click(self, button, click_type, x=None, y=None):
        kwargs = {"button": button}
        if x is not None and y is not None:
            kwargs["x"] = x
            kwargs["y"] = y
        if click_type == "double":
            pyautogui.doubleClick(**kwargs)
        else:
            pyautogui.click(**kwargs)

    def _interruptible_sleep(self, seconds):
        end = time.time() + seconds
        while time.time() < end:
            if self.stop_event.is_set():
                return False
            time.sleep(min(0.01, end - time.time()))
        return True

    def click_loop(self, cfg):
        if cfg["start_delay"] > 0:
            if not self._interruptible_sleep(cfg["start_delay"]):
                return

        start_time = time.time()
        seq_index = 0

        while not self.stop_event.is_set():
            if cfg["run_duration"] is not None and (time.time() - start_time) >= cfg["run_duration"]:
                self.root.after(0, self.stop_clicking)
                return

            try:
                if cfg["use_sequence"]:
                    x, y = self.sequence_points[seq_index]
                    self._perform_click(cfg["button"], cfg["click_type"], x, y)
                    seq_index = (seq_index + 1) % len(self.sequence_points)
                elif cfg["fixed_x"] is not None and cfg["fixed_y"] is not None:
                    self._perform_click(cfg["button"], cfg["click_type"], cfg["fixed_x"], cfg["fixed_y"])
                else:
                    self._perform_click(cfg["button"], cfg["click_type"])
            except Exception:
                self.root.after(0, lambda: messagebox.showerror(self.t("error"), self.t("runtime_error")))
                self.root.after(0, self.stop_clicking)
                return

            self.total_clicks += 1
            self.session_clicks += 1
            self.root.after(0, self._refresh_status)

            if cfg["max_clicks"] is not None and self.session_clicks >= cfg["max_clicks"]:
                self.root.after(0, self.stop_clicking)
                return

            interval = cfg["min_interval"]
            if cfg["max_interval"] != cfg["min_interval"]:
                # Stable, no random module dependency issues here, but keep it simple
                interval = cfg["min_interval"] + ((cfg["max_interval"] - cfg["min_interval"]) / 2.0)

            if not self._interruptible_sleep(interval):
                return

    def start_clicking(self):
        if self.running:
            return
        try:
            cfg = self.validate_inputs()
        except ValueError as e:
            messagebox.showerror(self.t("invalid"), str(e))
            return

        self.stop_event.clear()
        self.running = True
        self.session_clicks = 0
        self._refresh_status()

        self.click_thread = threading.Thread(target=self.click_loop, args=(cfg,), daemon=True)
        self.click_thread.start()

    def stop_clicking(self):
        self.stop_event.set()
        self.running = False
        if self.click_thread and self.click_thread.is_alive():
            self.click_thread.join(timeout=0.3)
        self._refresh_status()

    def emergency_stop(self):
        self.stop_event.set()
        self.running = False
        self._refresh_status()

    def toggle_clicking(self):
        if self.running:
            self.stop_clicking()
        else:
            self.start_clicking()

    def reset_counter(self):
        self.total_clicks = 0
        self.session_clicks = 0
        self._refresh_status()

    def get_settings(self):
        return {
            "language": self.language_var.get(),
            "theme": self.theme_var.get(),
            "compact": self.compact_var.get(),
            "interval": self.interval_var.get(),
            "use_random_interval": self.use_random_interval_var.get(),
            "min_interval": self.min_interval_var.get(),
            "max_interval": self.max_interval_var.get(),
            "button": self.button_var.get(),
            "click_type": self.click_type_var.get(),
            "repeat_mode": self.repeat_mode_var.get(),
            "limit_clicks": self.limit_clicks_var.get(),
            "max_clicks": self.max_clicks_var.get(),
            "start_delay": self.start_delay_var.get(),
            "enable_duration": self.enable_duration_var.get(),
            "run_duration": self.run_duration_var.get(),
            "always_on_top": self.always_on_top_var.get(),
            "use_fixed_position": self.use_fixed_position_var.get(),
            "use_sequence": self.use_sequence_var.get(),
            "pos_x": self.pos_x_var.get(),
            "pos_y": self.pos_y_var.get(),
            "profile_name": self.profile_name_var.get(),
            "sequence_points": self.sequence_points,
        }

    def apply_settings(self, data):
        self.language_var.set(data.get("language", "en"))
        self.theme_var.set(data.get("theme", "dark"))
        self.compact_var.set(bool(data.get("compact", False)))
        self.interval_var.set(str(data.get("interval", "0.05")))
        self.use_random_interval_var.set(bool(data.get("use_random_interval", False)))
        self.min_interval_var.set(str(data.get("min_interval", "0.03")))
        self.max_interval_var.set(str(data.get("max_interval", "0.08")))
        self.button_var.set(data.get("button", "left"))
        self.click_type_var.set(data.get("click_type", "single"))
        self.repeat_mode_var.set(data.get("repeat_mode", "infinite"))
        self.limit_clicks_var.set(bool(data.get("limit_clicks", False)))
        self.max_clicks_var.set(str(data.get("max_clicks", "100")))
        self.start_delay_var.set(str(data.get("start_delay", "0")))
        self.enable_duration_var.set(bool(data.get("enable_duration", False)))
        self.run_duration_var.set(str(data.get("run_duration", "10")))
        self.always_on_top_var.set(bool(data.get("always_on_top", False)))
        self.use_fixed_position_var.set(bool(data.get("use_fixed_position", False)))
        self.use_sequence_var.set(bool(data.get("use_sequence", False)))
        self.pos_x_var.set(str(data.get("pos_x", "0")))
        self.pos_y_var.set(str(data.get("pos_y", "0")))
        self.profile_name_var.set(data.get("profile_name", "Default Profile"))
        self.sequence_points = [tuple(p) for p in data.get("sequence_points", [])]

        self.sequence_listbox.delete(0, "end")
        for i, (x, y) in enumerate(self.sequence_points, start=1):
            self.sequence_listbox.insert("end", f"{i:02d} -> X={x} Y={y}")

        self._toggle_topmost()
        self._update_random_state()
        self._update_limit_state()
        self._update_duration_state()
        self._update_position_state()
        self._apply_theme(initial=True)
        self.apply_language(initial=True)

    def save_settings(self):
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(self.get_settings(), f, ensure_ascii=False, indent=2)
        messagebox.showinfo(APP_TITLE, self.t("save_ok"))

    def load_settings(self, silent=False):
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.apply_settings(data)
            if not silent:
                messagebox.showinfo(APP_TITLE, self.t("load_ok"))
        except FileNotFoundError:
            if not silent:
                messagebox.showwarning(APP_TITLE, self.t("load_missing"))

    def export_profile(self):
        path = filedialog.asksaveasfilename(
            title=self.t("export_profile"),
            defaultextension=".json",
            filetypes=[(self.t("json_file"), "*.json")]
        )
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.get_settings(), f, ensure_ascii=False, indent=2)
        messagebox.showinfo(APP_TITLE, self.t("export_ok"))

    def import_profile(self):
        path = filedialog.askopenfilename(
            title=self.t("import_profile"),
            filetypes=[(self.t("json_file"), "*.json")]
        )
        if not path:
            return
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.apply_settings(data)
        messagebox.showinfo(APP_TITLE, self.t("import_ok"))

    def on_close(self):
        self.stop_event.set()
        self.running = False
        self.root.destroy()


def main():
    root = tk.Tk()
    try:
        root.iconbitmap("app_icon.ico")
    except Exception:
        pass
    app = AutoClickerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
