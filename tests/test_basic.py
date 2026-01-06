from focuspy.version import __version__
from focuspy.engine import PomodoroEngine
from focuspy.states import TimerState


def test_version_exists():
    assert isinstance(__version__, str)
    assert __version__.count(".") >= 1


def test_engine_initial_state():
    engine = PomodoroEngine()

    assert engine.state == TimerState.WORK
    assert engine.remaining > 0
    assert engine.running is False
    assert engine.pomodoro == 0


def test_engine_tick_decreases_time():
    engine = PomodoroEngine()

    engine.start()
    initial = engine.remaining

    engine.tick()

    assert engine.remaining == initial - 1
