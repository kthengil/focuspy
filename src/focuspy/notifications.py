import tkinter as tk
from focuspy.states import TimerState


class NotificationManager:
    """
    Fullscreen notifications.

    Behavior:
    - OK      → acknowledge and continue
    - CLOSE   → dismiss only
    - START   → implicitly acknowledge (handled by UI via close())
    """

    _active_window = None
    _on_ack = None

    @classmethod
    def show(cls, root, next_state, pomodoro_count, on_ack=None):
        # Prevent stacking notifications
        if cls._active_window is not None:
            return

        win = tk.Toplevel(root)
        cls._active_window = win
        cls._on_ack = on_ack

        win.title("🍅 FocusPy")
        win.attributes("-topmost", True)
        win.attributes("-fullscreen", True)

        bg, fg = cls._theme(next_state)
        win.configure(bg=bg)

        # ---------- Content ---------- #

        label = tk.Label(
            win,
            text=cls._message(next_state, pomodoro_count),
            font=("Arial", 28, "bold"),
            bg=bg,
            fg=fg,
            wraplength=1000,
            justify="center"
        )
        label.pack(expand=True)

        # ---------- Actions ---------- #

        btn_bar = tk.Frame(win, bg=bg)
        btn_bar.pack(pady=40)

        tk.Button(
            btn_bar,
            text="OK",
            font=("Arial", 16, "bold"),
            bg="#1E1E1E",
            fg="white",
            activebackground="#333333",
            activeforeground="white",
            relief="raised",
            bd=3,
            padx=30,
            pady=12,
            cursor="hand2",
            command=cls._acknowledge
        ).pack(side="left", padx=20)

        tk.Button(
            btn_bar,
            text="CLOSE",
            font=("Arial", 16, "bold"),
            bg="#424242",
            fg="white",
            activebackground="#616161",
            activeforeground="white",
            relief="raised",
            bd=3,
            padx=30,
            pady=12,
            cursor="hand2",
            command=cls.close
        ).pack(side="right", padx=20)

        # ESC → dismiss only
        win.bind("<Escape>", lambda e: cls.close())

        # Cleanup if user closes via window manager
        win.protocol("WM_DELETE_WINDOW", cls.close)

    # ---------------- lifecycle ---------------- #

    @classmethod
    def _acknowledge(cls):
        """
        OK button behavior:
        - Close notification
        - Continue workflow
        """
        cb = cls._on_ack
        cls.close()
        if cb:
            cb()

    @classmethod
    def close(cls):
        """
        Close notification safely.
        Can be called from UI (START button).
        """
        if cls._active_window:
            try:
                cls._active_window.destroy()
            except Exception:
                pass
            finally:
                cls._active_window = None
                cls._on_ack = None

    # ---------------- helpers ---------------- #

    @staticmethod
    def _message(next_state: TimerState, pomodoro_count: int) -> str:
        if next_state == TimerState.WORK:
            return "Break over!\nTime to focus."
        if next_state == TimerState.SHORT_BREAK:
            return "Work session complete!\nTake a short break."
        if next_state == TimerState.LONG_BREAK:
            return "Great work!\nEnjoy a long break."
        if next_state == TimerState.COMPLETE:
            return (
                "🎉 Completed 16 Pomodoros 🍅\n\n"
                "You’ve completed a full focus cycle.\n\n"
                "Press RESET to start again."
            )
        return ""

    @staticmethod
    def _theme(next_state: TimerState):
        return {
            # 🔵 Techno Blue → Work starts
            TimerState.WORK: ("#0D47A1", "#FFFFFF"),

            # 🟢 Bright Green → Short break
            TimerState.SHORT_BREAK: ("#66BB6A", "#1B5E20"),

            # 🟢 Green → Long break
            TimerState.LONG_BREAK: ("#2E7D32", "#FFFFFF"),

            # 🟣 Completion
            TimerState.COMPLETE: ("#4A148C", "#FFFFFF"),
        }[next_state]
