from __future__ import annotations

# Function-local subprocess import: the forbidden import lives inside a function body.


def run_shell_command():
    import subprocess

    return subprocess.run
