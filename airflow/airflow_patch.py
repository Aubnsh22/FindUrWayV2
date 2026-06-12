"""Patch Airflow for Windows compatibility. Run as: python airflow_patch.py <airflow args>"""
import signal
import contextlib
import sys
import os

# Patch before any Airflow imports
for _sig, _num in [
    ('SIGALRM', 15), ('SIGQUIT', 3), ('SIGPIPE', 13), ('SIGCHLD', 17),
    ('SIGHUP', 1), ('SIGUSR1', 10), ('SIGUSR2', 12), ('SIGTSTP', 18),
    ('SIGCONT', 19), ('SIGTTIN', 21), ('SIGTTOU', 22), ('SIGWINCH', 28),
    ('SIGPROF', 27),
]:
    if not hasattr(signal, _sig):
        setattr(signal, _sig, _num)

# Patch signal.signal to skip unsupported signals on Windows
_orig_signal = signal.signal
def _patched_signal(signalnum, handler):
    try:
        return _orig_signal(signalnum, handler)
    except (ValueError, OSError):
        return None
signal.signal = _patched_signal

os.environ['AIRFLOW__SCHEDULER__ENABLE_HEALTH_CHECK'] = 'False'

import airflow.utils.db as db_module

@contextlib.contextmanager
def _noop_timeout(seconds=1200, msg="Timed out"):
    yield

db_module.timeout_with_traceback = _noop_timeout

if __name__ == '__main__':
    from multiprocessing import freeze_support
    freeze_support()

    # Fix argv so airflow CLI sees the correct program name
    if sys.argv[0].endswith("airflow_patch.py"):
        sys.argv[0] = "airflow"
    from airflow.__main__ import main
    main()
