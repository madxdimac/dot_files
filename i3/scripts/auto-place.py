#!/usr/bin/env python3
"""Spill new windows over to the other monitor when this one is full.

Works with the paired workspaces from ws-pair.py ("N:L" on the left
monitor, "N:R" on the right). When a new tiling window opens on N:L and
N:L already had 2+ windows, while N:R has 0 or 1, the window is moved to
N:R (and focused). Same the other way around. Otherwise it stays put.
Floating windows and dialogs are ignored.
"""
import json
import subprocess
import time

FULL = 2   # this many windows already on a monitor = full
ROOM = 1   # the other monitor has room if it has at most this many


def i3(*args):
    return subprocess.run(["i3-msg", *args], capture_output=True, text=True).stdout


def tiling_windows(node):
    """Count tiling windows under a node (floating windows are not counted)."""
    if node.get("window") and not node.get("nodes"):
        return 1
    return sum(tiling_windows(c) for c in node.get("nodes", []))


def find_workspaces(node, out):
    if node.get("type") == "workspace":
        out[node["name"]] = node
        return
    for c in node.get("nodes", []):
        find_workspaces(c, out)


def contains_tiling(node, con_id):
    if node.get("id") == con_id:
        return True
    return any(contains_tiling(c, con_id) for c in node.get("nodes", []))


def handle_new(con_id):
    workspaces = {}
    find_workspaces(json.loads(i3("-t", "get_tree") or "{}"), workspaces)
    for name, ws in workspaces.items():
        if not contains_tiling(ws, con_id):
            continue  # not here, or it opened floating
        num, sep, side = name.partition(":")
        if not sep or side not in ("L", "R"):
            return
        other_name = f"{num}:{'R' if side == 'L' else 'L'}"
        here = tiling_windows(ws) - 1          # windows before the new one
        there = tiling_windows(workspaces[other_name]) if other_name in workspaces else 0
        if here >= FULL and there <= ROOM:
            i3(f'[con_id={con_id}] move container to workspace "{other_name}"; '
               f'[con_id={con_id}] focus')
        return


def main():
    while True:
        try:
            proc = subprocess.Popen(
                ["i3-msg", "-t", "subscribe", "-m", '["window"]'],
                stdout=subprocess.PIPE, text=True)
            for line in proc.stdout:
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if event.get("change") == "new":
                    handle_new(event["container"]["id"])
        except Exception:
            pass
        # i3 restarted or IPC dropped: wait and reconnect
        time.sleep(1)


if __name__ == "__main__":
    main()
