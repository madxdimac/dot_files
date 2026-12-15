#!/usr/bin/env python3
"""Paired workspaces across two monitors.

Each workspace number N is really two i3 workspaces:
  "N:L" pinned to the left monitor, "N:R" pinned to the right monitor.

  ws-pair.py switch N   show N on both monitors, keep focus on the current monitor
  ws-pair.py move N     send the focused window to N on the monitor it is already on
  ws-pair.py desktop    "show desktop" toggle: switch both monitors to the empty
                        "desktop:L"/"desktop:R" pair; run again to go back
"""
import json
import os
import subprocess
import sys

DESKTOP = "desktop"
# remembers which workspace number to return to after "show desktop"
STATE = os.path.join(os.environ.get("XDG_RUNTIME_DIR", "/tmp"), "i3-desktop-prev")


def i3(cmd):
    subprocess.run(["i3-msg", "-q", cmd])


def focused():
    """Return (number/name, side) of the focused workspace, e.g. ("2", "L")."""
    out = subprocess.run(["i3-msg", "-t", "get_workspaces"],
                         capture_output=True, text=True).stdout
    for w in json.loads(out or "[]"):
        if w["focused"]:
            n, _, side = w["name"].partition(":")
            return n, ("R" if side == "R" else "L")
    return "1", "L"


def switch(n, side):
    other = "L" if side == "R" else "R"
    # switch the other monitor first so focus ends on the current one
    i3(f'workspace "{n}:{other}"; workspace "{n}:{side}"')


def main():
    if len(sys.argv) == 2 and sys.argv[1] == DESKTOP:
        cur, side = focused()
        if cur == DESKTOP:
            try:
                with open(STATE) as f:
                    prev = f.read().strip() or "1"
            except OSError:
                prev = "1"
            switch(prev, side)
        else:
            with open(STATE, "w") as f:
                f.write(cur)
            switch(DESKTOP, side)
        return

    if len(sys.argv) != 3 or sys.argv[1] not in ("switch", "move"):
        sys.exit("usage: ws-pair.py switch|move N  |  ws-pair.py desktop")
    action, n = sys.argv[1], sys.argv[2]
    _, side = focused()
    if action == "switch":
        switch(n, side)
    else:
        i3(f'move container to workspace "{n}:{side}"')


if __name__ == "__main__":
    main()
