# dots

My terminal, the same on every Linux distro: kitty, zsh, tmux, nvim, starship,
fzf, lazygit, btop, yazi, bat, eza, fd, ripgrep and zoxide. One command changes
the colors and the font of all of it, live.

![Six themes on the same windows](screenshot.jpg)

    git clone https://github.com/0xrreda/dots.git ~/dots
    ~/dots/install.sh

Then open kitty. Where storage is limited, like a 42 cluster, use
`install.sh --small`: it skips Node and the web and Python language servers.

Every tool is downloaded into `~/.local` at a fixed version and checked against
its checksum, so it does not matter what the distro ships. `sudo` is only used
if git, curl, tar, xz, unzip, zsh, gcc or make is missing. Old configs are moved to
`~/.local/state/dots/backup`.

Needs x86_64 and glibc, so not Alpine or NixOS.

## Themes

    theme              # pick one with a live preview
    theme unit-01      # switch
    theme back         # previous theme
    theme list

| Theme | Mood | Font |
| --- | --- | --- |
| `cbrpnkd` | rusty industrial cyberpunk | SF Mono |
| `unit-01` | Evangelion purple and acid green | Hurmit |
| `blacklight` | fluorescent 70s velvet poster | Fantasque Sans |
| `city-783` | red signs on wet concrete | Shure Tech Mono |
| `retro-82` | teal and amber mainframe | IBM 3270 |
| `lumon` | the cold office from Severance | Departure Mono |
| `sakura-mochi` | hot pink and leaf green | Comic Shanns |
| `deckard` | neon rain at midnight | Space Mono |
| `akane` | Japanese red at dusk | Victor Mono, cursive italics |
| `dune` | spice, sand and blue eyes | Monofur |
| `phosphor` | old green screen, one amber lamp | BigBlue Terminal |
| `kanagawa`, `oldworld`, `oxocarbon` | calmer | SF Mono |

A theme is one file in `themes/`: its font, font size and colors. To add one,
copy a file, change it, and run `theme NAME`. The files in `templates/` say where
each color goes. New fonts go in `fonts.txt`, then run `./install.sh`.

To keep one font for every theme on a computer, put `font_family` and
`font_size` in `~/.config/kitty/local.conf`.

## 42

- `norminette`, `c_formatter_42`, `flake8` and `mypy` are installed.
- In nvim, F1 adds the 42 header, and C files are formatted for the norm on save.
- If your 42 login is not your Linux username, add `export LOGIN_42=login` to
  `~/.zshrc.local`.

## Changing things

The configs in `~` are links into this folder, so edit them as usual, then
commit and push. On another computer, run `git pull && ./install.sh`.

- `config/`: the configs
- `tools.txt`, `fonts.txt`: what to download, with checksums
- `~/.zshrc.local`, `~/.config/kitty/local.conf`: settings for one computer;
  never committed

If you move this folder, run `./install.sh` again.

## Undo

    ./install.sh --undo

This removes the links, tools and fonts, and puts the old configs back.

## Credits

The tmux status bar is [tokyo-night-tmux](https://github.com/janoamaral/tokyo-night-tmux)
(license in `config/tmux/status`). nvim colors are applied by
[tokyonight.nvim](https://github.com/folke/tokyonight.nvim). Palettes:
OldWorld, Kanagawa, Oxocarbon, [Akane](https://github.com/Grenish/omarchy-akane-theme),
and C B R P N K D, Unit-01, Blacklight, City 783, Retro 82, Lumon, Sakura Mochi,
Deckard and Dune, adapted from [OldJobobo's Omarchy themes](https://github.com/OldJobobo).
Fonts come from [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) and
[Departure Mono](https://github.com/rektdeckard/departure-mono).
