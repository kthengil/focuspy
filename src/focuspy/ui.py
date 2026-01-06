import sys
import re
import tkinter as tk
from pathlib import Path

from focuspy.engine import PomodoroEngine
from focuspy.states import TimerState
from focuspy.notifications import NotificationManager
from focuspy.version import __version__


class PomodoroUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("FocusPy 🧠")
        self.root.geometry("360x480")
        self.root.resizable(False, False)


        # ---------------- Theme ---------------- #
        self.BG = "#000000"
        self.root.configure(bg=self.BG)

        # ---------------- Icons ---------------- #
        assets = Path(__file__).parent / "assets"
        try:
            self.root.iconphoto(True, tk.PhotoImage(file=assets / "icon.png"))
        except Exception:
            pass

        if sys.platform.startswith("win"):
            try:
                self.root.iconbitmap(assets / "icon.ico")
            except Exception:
                pass

        # ---------------- Menu ---------------- #
        menubar = tk.Menu(
            self.root,
            bg="#111111",
            fg="white",
            activebackground="#001111",
            activeforeground="white",
            relief="flat"
        )
        menubar.add_command(
            label="About",
            command=lambda: self._show_markdown_file(
                f"FocusPy v{__version__}", "ABOUT.md"
            )
        )

        menubar.add_command(
            label="User Guide",
            command=lambda: self._show_markdown_file("FocusPy — User Guide", "USERGUIDE.md")
        )
        menubar.add_command(
            label="License",
            command=lambda: self._show_markdown_file("License", "LICENSE.md")
        )

        self.root.config(menu=menubar)

        # ---------------- Engine ---------------- #
        self.engine = PomodoroEngine()
        self._last_state = self.engine.state

        self._build_ui()
        self._tick()

    # ================= UI ================= #
    def _build_ui(self):
        assets = Path(__file__).parent / "assets"

        # ---------- Branding ----------
        header = tk.Frame(self.root, bg=self.BG)
        header.pack(pady=(6, 2))

        self.logo_img = tk.PhotoImage(file=assets / "logo.png")
        tk.Label(header, image=self.logo_img, bg=self.BG).pack()

        # ---------- State + Timer (same row) ----------
        top_row = tk.Frame(self.root, bg=self.BG)
        top_row.pack(pady=(6, 2))

        self.state_lbl = tk.Label(
            top_row,
            font=("Arial", 24, "bold"),
            bg=self.BG,
            fg="white"
        )
        self.state_lbl.pack(side="left", padx=(0, 10))

        self.time_lbl = tk.Label(
            top_row,
            font=("Arial", 24, "bold"),
            bg=self.BG,
            fg="white"
        )
        self.time_lbl.pack(side="left")

        # ---------- Pomodoro count ----------
        self.count_lbl = tk.Label(
            self.root,
            font=("Arial", 10),
            bg=self.BG,
            fg="#B0B0B0"
        )
        self.count_lbl.pack(pady=(2, 6))

        # ---------- Start / Pause ----------
        self.start_btn = tk.Button(
            self.root,
            font=("Arial", 13, "bold"),
            width=10,
            height=1,
            bg="#1E1E1E",
            fg="white",
            activebackground="#333333",
            activeforeground="white",
            relief="raised",
            bd=2,
            command=self.toggle
        )
        self.start_btn.pack(pady=(0, 4))

        # ---------- End Work Session container ----------
        self.end_work_frame = tk.Frame(self.root, bg=self.BG)
        self.end_work_frame.pack(pady=(0, 6))

        self.end_work_btn = tk.Button(
            self.end_work_frame,
            text="END WORK SESSION",
            font=("Arial", 10, "bold"),
            bg="#E66767",
            fg="#DDDDDD",
            activebackground="#FD5757",
            activeforeground="white",
            relief="raised",
            bd=1,
            padx=8,
            pady=4,
            command=self.end_work_session
        )
        # (packed dynamically)

        # ---------- Bottom Bar ----------
        bottom = tk.Frame(self.root, bg=self.BG)
        bottom.pack(side="bottom", fill="x", pady=8)

        tk.Button(
            bottom,
            text="RESET SESSION",
            font=("Arial", 10, "bold"),
            bg="#1E1E1E",
            fg="white",
            activebackground="#333333",
            activeforeground="white",
            relief="raised",
            bd=1,
            padx=8,
            pady=4,
            command=self.reset_session
        ).pack(side="left", padx=8)

        tk.Button(
            bottom,
            text="RESET DAY",
            font=("Arial", 10, "bold"),
            bg="#1E1E1E",
            fg="white",
            activebackground="#333333",
            activeforeground="white",
            relief="raised",
            bd=1,
            padx=8,
            pady=4,
            command=self.reset_all
        ).pack(side="right", padx=8)


    # ================= Markdown Viewer ================= #

    def _show_markdown_file(self, title: str, filename: str):
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("520x720")
        win.resizable(False, False)
        win.transient(self.root)
        win.grab_set()
        win.configure(bg=self.BG)

        frame = tk.Frame(win, bg=self.BG)
        frame.pack(fill="both", expand=True, padx=15, pady=10)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")

        text = tk.Text(
            frame,
            wrap="word",
            yscrollcommand=scrollbar.set,
            bg="#001A2B",
            fg="white",
            insertbackground="white",
            font=("Arial", 11),
            padx=12,
            pady=8,
            relief="flat"
        )
        text.pack(fill="both", expand=True)
        scrollbar.config(command=text.yview)

        self._setup_markdown_tags(text)

        try:
            path = Path(__file__).parent / filename
            content = path.read_text(encoding="utf-8")
        except Exception as e:
            content = f"Unable to load {filename}\n\n{e}"

        self._render_markdown(text, content)
        text.config(state="disabled")

        tk.Button(
            win, text="CLOSE",
            font=("Arial", 11, "bold"),
            bg="#1E1E1E",
            fg="white",
            command=win.destroy
        ).pack(pady=12)

        win.bind("<Escape>", lambda e: win.destroy())

    # ---------------- Markdown helpers ---------------- #

    def _setup_markdown_tags(self, t: tk.Text):
        t.tag_configure("h1", font=("Arial", 18, "bold"))
        t.tag_configure("h2", font=("Arial", 15, "bold"))
        t.tag_configure("h3", font=("Arial", 13, "bold"))
        t.tag_configure("bold", font=("Arial", 11, "bold"))
        t.tag_configure("italic", font=("Arial", 11, "italic"))

    def _render_markdown(self, t: tk.Text, content: str):
        for line in content.splitlines():
            if line.startswith("### "):
                t.insert("end", line[4:] + "\n\n", "h3")
            elif line.startswith("## "):
                t.insert("end", line[3:] + "\n\n", "h2")
            elif line.startswith("# "):
                t.insert("end", line[2:] + "\n\n", "h1")
            elif line.startswith(("- ", "• ")):
                t.insert("end", "  • " + line[2:] + "\n")
            else:
                self._insert_inline_styles(t, line)
                t.insert("end", "\n")

    def _insert_inline_styles(self, t: tk.Text, line: str):
        while line:
            bold = re.search(r"\*\*(.+?)\*\*", line)
            italic = re.search(r"\*(.+?)\*", line)

            match = min(
                [m for m in (bold, italic) if m],
                key=lambda m: m.start(),
                default=None
            )

            if not match:
                t.insert("end", line)
                break

            t.insert("end", line[:match.start()])
            tag = "bold" if match == bold else "italic"
            t.insert("end", match.group(1), tag)
            line = line[match.end():]

    # ================= Logic ================= #

    def toggle(self):
        # User intent overrides notification
        NotificationManager.close()

        if self.engine.state != TimerState.COMPLETE:
            self.engine.running = not self.engine.running

        


    def end_work_session(self):
        if self.engine.state == TimerState.WORK and self.engine.running:
            self.engine.remaining = 0
            self.engine.tick()

    def reset_session(self):
        self.engine.reset_current()
        self._refresh()

    def reset_all(self):
        self.engine.reset_all()
        self._last_state = self.engine.state
        self._refresh()

    def _tick(self):
        self.engine.tick()
        self._refresh()
        self.root.after(1000, self._tick)

    def _refresh(self):
        state = self.engine.state

        self.state_lbl.config(text=state.value)
        self.time_lbl.config(text=self._fmt(self.engine.remaining))
        self.count_lbl.config(text=f"Completed Pomodoros: {self.engine.pomodoro}/16")

        if state != self._last_state:
            NotificationManager.show(
                self.root, state, self.engine.pomodoro,
                on_ack=self._resume_after_notification
            )
            self._last_state = state

        if state == TimerState.WORK and self.engine.running:
            if not self.end_work_btn.winfo_ismapped():
                self.end_work_btn.pack()
        else:
            if self.end_work_btn.winfo_ismapped():
                self.end_work_btn.pack_forget()

        self.start_btn.config(
            state="disabled" if state == TimerState.COMPLETE else "normal",
            text="DONE" if state == TimerState.COMPLETE
            else ("PAUSE" if self.engine.running else "START")
        )

    def _resume_after_notification(self):
        if self.engine.state != TimerState.COMPLETE:
            self.engine.start()

    @staticmethod
    def _fmt(sec: int) -> str:
        return f"{sec // 60:02d}:{sec % 60:02d}"

    def run(self):
        self.root.mainloop()
