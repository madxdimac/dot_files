# dot_files

My Linux desktop configs: an **i3** tiling setup for two monitors, the **rofi** launcher, **Neovim** (LazyVim) and an autostart entry. They all use the [Dracula](https://draculatheme.com/) colour theme and the JetBrainsMono Nerd Font.

| Folder | Goes in | What it is |
|---|---|---|
| `i3/` | `~/.config/i3/` | i3 window manager config and helper scripts |
| `rofi/` | `~/.config/rofi/` | Dracula theme for the rofi launcher |
| `nvim/` | `~/.config/nvim/` | Neovim config based on the LazyVim starter |
| `autostart/` | `~/.config/autostart/` | XDG autostart entry for the Plank dock |

## Install

Copy or symlink each folder into `~/.config`:

```sh
git clone https://github.com/madxdimac/dot_files.git ~/dev/dot_files
for d in i3 rofi nvim autostart; do ln -sfn ~/dev/dot_files/$d ~/.config/$d; done
```

Back up any configs you already have before you do this.

## i3

`i3/config` is set up for two 1920×1080 monitors: `DVI-D-0` on the left (primary) and `HDMI-A-0` on the right. If your outputs have other names, change the `xrandr` line and the `workspace … output` lines.

**Look**
- Dracula colours for window borders (purple for the focused window)
- 2px borders with no title bars (`$mod+t` toggles them), 4px inner gaps
- picom compositor for rounded corners, shadows and fading
- Wallpaper set with `feh`

**Started with i3**
- Polybar (`madbar`), restarted on every reload
- picom, nm-applet, and XDG autostart entries through `dex`
- `xss-lock`, which locks the screen with `betterlockscreen` before suspend
- `auto-place.py` (see below)

### Paired workspaces

Each workspace number is a pair: `N:L` on the left monitor and `N:R` on the right. `scripts/ws-pair.py` makes both monitors switch together.

| Keys | Action |
|---|---|
| `$mod+1`…`4` | Switch both monitors to workspace N |
| `$mod+Shift+1`…`4` | Move the focused window to workspace N on the same monitor |
| `$mod+Shift+d` | Show desktop: switch both monitors to an empty pair, press again to go back |

### Scripts

- **`ws-pair.py`**: the paired-workspace switching described above.
- **`auto-place.py`**: runs in the background. When a new tiled window opens on a monitor that already has 2 or more windows, and the other monitor has 0 or 1, the window moves to the other monitor. Floating windows and dialogs are left alone.
- **`minimize.py`**: sends the focused window to the scratchpad, like minimizing it. It marks floating windows so the Polybar taskbar can restore them as floating.

### Keybindings

`$mod` is the Super (Windows) key. Focus and movement use both `j k l ;` and the arrow keys.

| Keys | Action |
|---|---|
| `$mod+Return` | Terminal |
| `$mod+d` | rofi app launcher |
| `$mod+Tab` | rofi window switcher |
| `$mod+Shift+f` | Thunar file manager |
| `$mod+p` | pavucontrol (volume mixer) |
| `$mod+Shift+q` | Close window |
| `$mod+Shift+minus` / `$mod+minus` | Minimize to scratchpad / show scratchpad |
| `$mod+r` | Resize mode |
| `$mod+Shift+g` | Gaps mode (`+` / `-` to change, `0` to reset) |
| `$mod+Shift+x` | Lock screen |
| `$mod+Shift+e` | Power menu |
| `$mod+Shift+c` / `$mod+Shift+r` | Reload config / restart i3 |
| `Print` / `Shift+Print` | Screenshot of the whole screen / a selected area, saved to `~/Pictures` and copied to the clipboard |
| Volume and mic-mute keys | Change audio with `pactl` |

pavucontrol, Blueman, the network connection editor, `sysmon`, and dialog or pop-up windows always open floating.

### Dependencies

`i3`, `picom`, `polybar`, `rofi`, `dex`, `feh`, `xrandr`, `betterlockscreen`, `xss-lock`, `maim`, `xclip`, `pactl`, `nm-applet`, `thunar`, `pavucontrol`, `python3`

Some files the config uses are **not** in this repo:
- `~/.config/picom/picom.conf`
- the Polybar config (`madbar`) and `~/.config/polybar/scripts/powermenu.sh`
- the wallpaper at `/usr/share/backgrounds/ign_unsplash41.png`

## rofi

`rofi/config.rasi` is a Dracula theme with app icons, a purple highlight and rounded corners on a 500×300 window. One click opens an entry, where rofi normally needs a double-click.

## Neovim

The [LazyVim](https://www.lazyvim.org/) starter with a few changes:
- Dracula (`Mofiqul/dracula.nvim`) is the default colour scheme. Gruvbox, Nord, Solarized, Kanagawa, Everforest, One Dark and Rosé Pine are installed so you can switch to them.
- Relative line numbers are turned off.

Plugins are installed the first time you start `nvim`. `lazy-lock.json` pins their versions.

## Autostart

`autostart/Plank.desktop` starts the Plank dock, but only in XFCE. Under i3 it is off, because i3 keeps the dock's full height free even when the dock hides itself.
