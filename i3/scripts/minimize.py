#!/usr/bin/env python3
"""Minimize the focused window to the scratchpad, remembering if it floated.

Floating windows get a hidden "_tbfloat_<id>" mark; the polybar taskbar
(~/.config/polybar/scripts/taskbar-pick.py) restores those floating and
everything else tiled.
"""
import json
import subprocess

MARK = "_tbfloat_"


def find_focused(node, floating=False):
    if node.get("focused") and node.get("window"):
        return node, floating
    for c in node.get("nodes", []):
        r = find_focused(c, floating)
        if r:
            return r
    for c in node.get("floating_nodes", []):
        r = find_focused(c, True)
        if r:
            return r
    return None


def main():
    tree = json.loads(subprocess.run(["i3-msg", "-t", "get_tree"],
                                     capture_output=True, text=True).stdout)
    found = find_focused(tree)
    if not found:
        return
    win, floating = found
    cid = win["id"]
    cmds = [f"[con_id={cid}] unmark {m}" for m in win.get("marks", [])
            if m.startswith(MARK)]
    if floating:
        cmds.append(f"[con_id={cid}] mark --add {MARK}{cid}")
    cmds.append(f"[con_id={cid}] move scratchpad")
    subprocess.run(["i3-msg", "; ".join(cmds)], stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    main()
