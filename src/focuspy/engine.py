from focuspy.states import TimerState
from focuspy import config


class PomodoroEngine:
    """
    Pomodoro state machine driven entirely by config.py
    """

    def __init__(self):
        self.reset_all()

    # ---------------- core loop ---------------- #

    def tick(self):
        if not self.running:
            return

        if self.remaining > 0:
            self.remaining -= 1
            return

        self._advance_state()

    # ---------------- transitions ---------------- #

    def _advance_state(self):
        if self.state == TimerState.WORK:
            self._on_work_complete()

        elif self.state in (TimerState.SHORT_BREAK, TimerState.LONG_BREAK):
            self._start_work()

    def _on_work_complete(self):
        """
        Decide next break immediately after work.
        """
        self.pomodoro += 1
        self.running = False

        # End of full cycle (16)
        if self.pomodoro % 16 == 0:
            self.state = TimerState.COMPLETE
            return

        # Extended long break (8)
        if self.pomodoro % 8 == 0:
            self.state = TimerState.LONG_BREAK
            self.remaining = config.EXTENDED_LONG_BREAK
            return

        # Long break (4, 12)
        if self.pomodoro % 4 == 0:
            self.state = TimerState.LONG_BREAK
            self.remaining = config.LONG_BREAK
            return

        # Short break
        self.state = TimerState.SHORT_BREAK
        self.remaining = config.SHORT_BREAK


    def _start_work(self):
        self.state = TimerState.WORK
        self.remaining = config.WORK_DURATION
        self.running = False

    # ---------------- controls ---------------- #

    def start(self):
        if self.state != TimerState.COMPLETE:
            self.running = True

    def reset_current(self):
        """
        Reset only the current phase.
        """
        if self.state == TimerState.WORK:
            self.remaining = config.WORK_DURATION

        elif self.state == TimerState.SHORT_BREAK:
            self.remaining = config.SHORT_BREAK

        elif self.state == TimerState.LONG_BREAK:
            # Restore correct long-break duration from SESSION_PLAN
            for (start, end), duration in config.SESSION_PLAN.items():
                if start <= self.pomodoro <= end:
                    self.remaining = duration
                    break

        self.running = False

    def reset_all(self):
        """
        Reset the entire Pomodoro day.
        """
        self.state = TimerState.WORK
        self.remaining = config.WORK_DURATION
        self.pomodoro = 0
        self.running = False
