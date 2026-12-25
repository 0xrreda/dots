# dots

My terminal, the same on every Linux distro: kitty, zsh, tmux, nvim, starship,
fzf, lazygit, btop, yazi, bat, eza, fd, ripgrep and zoxide. One command changes
the colors, the font and the wallpaper, live.

![The three themes with their wallpapers, and the menu](screenshot.jpg)

    git clone https://github.com/0xrreda/dots.git ~/dots
    ~/dots/install.sh

Then open kitty. Where storage is limited, like a 42 cluster, use
`install.sh --small`: it skips Node and the web and Python language servers.

Every tool is downloaded into `~/.local` at a fixed version and checked against
its checksum, so it does not matter what the distro ships. `sudo` is only used
if git, curl, tar, xz, unzip, zsh, gcc or make is missing. Old configs are moved to
`~/.local/state/dots/backup`.

Needs x86_64 and glibc, so not Alpine or NixOS.

## Themes, fonts and wallpapers

    theme                 # menu with a live preview, Tab: themes, fonts, wallpapers
    theme -t [NAME]       # next theme, or NAME
    theme -f [NAME]       # next font, or NAME
    theme -w [NAME]       # next wallpaper of this theme, or NAME
    theme -b              # back to how it was before
    theme -l              # list everything

Flags can be combined: `theme -t dune -f monofur -w spice-flows`. The font stays
when the theme changes, and each theme remembers its last wallpaper.

| Theme | Mood | Wallpapers |
| --- | --- | --- |
| `cbrpnkd` | rusty industrial cyberpunk | robots, masks and a night city |
| `dune` | spice, sand and blue eyes | deserts, worms and Arrakis |
| `oldworld` | calm, dusty colors | old landscape paintings |

Fonts: `sf-mono`, `departure`, `3270`, `bigblue`, `comic-shanns`, `fantasque`,
`hurmit`, `monofur`, `shure-tech`, `space-mono` and `victor`.

- **New wallpaper**: put the picture in `wallpapers/THEME/`.
- **New theme**: copy a file in `themes/` and change its colors. The files in
  `templates/` say where each color goes.
- **New font**: add it to `fonts.txt`, then run `./install.sh`.

Wallpapers work on GNOME, KDE, sway, Hyprland (with swww or awww), and anywhere
else that has `feh`.

## 42

- `norminette`, `c_formatter_42`, `flake8` and `mypy` are installed.
- In nvim, F1 adds the 42 header, and C files are formatted for the norm on save.
- If your 42 login is not your Linux username, add `export LOGIN_42=login` to
  `~/.zshrc.local`.

## Changing things

The configs in `~` are links into this folder, so edit them as usual, then
commit and push. On another computer, run `git pull && ./install.sh`.

- `config/`: the configs
- `tools.txt`, `fonts.txt`, `wallpapers.txt`: what to download, with checksums
- `~/.zshrc.local`, `~/.config/kitty/local.conf`: settings for one computer;
  never committed

If you move this folder, run `./install.sh` again.

## Undo

    ./install.sh --undo

This removes the links, tools, fonts and wallpapers, and puts the old configs back.

## Credits

The tmux status bar is [tokyo-night-tmux](https://github.com/janoamaral/tokyo-night-tmux)
(license in `config/tmux/status`). nvim colors are applied by
[tokyonight.nvim](https://github.com/folke/tokyonight.nvim).

- Palettes: OldWorld by dgox16, and C B R P N K D and Dune, adapted from
  [OldJobobo's Omarchy themes](https://github.com/OldJobobo), which also have
  their wallpapers.
- The `oldworld` wallpapers are paintings from the
  [Cleveland Museum of Art](https://www.clevelandart.org/open-access) (CC0),
  cropped and tinted: Heade, Church, Homer, Inness, Jansson, Linnell, Howard and
  Ruisdael, in the order of the files.
- Fonts come from [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) and
  [Departure Mono](https://github.com/rektdeckard/departure-mono).
