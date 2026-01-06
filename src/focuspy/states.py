from enum import Enum

class TimerState(Enum):
    WORK = "Work"
    SHORT_BREAK = "Short Break"
    LONG_BREAK = "Long Break"
    COMPLETE = "Completed"
