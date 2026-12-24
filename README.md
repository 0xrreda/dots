# dots

My terminal, the same on every Linux distro: kitty, zsh, tmux, nvim, starship,
fzf, lazygit, btop, yazi, bat, eza, fd, ripgrep and zoxide. One command changes
the colors of all of it, live.

![Four themes on the same windows](screenshot.jpg)

    git clone https://github.com/0xrreda/dots.git ~/dots
    ~/dots/install.sh

Then open kitty.

Every tool is downloaded into `~/.local` at a fixed version and checked against
its checksum, so it does not matter what the distro ships. `sudo` is only used
if git, curl, tar, xz, unzip, zsh or gcc is missing. Old configs are moved to
`~/.local/state/dots/backup`.

Needs x86_64 and glibc, so not Alpine or NixOS.

## Themes

    theme              # pick one with a live preview
    theme kanagawa     # switch
    theme back         # previous theme
    theme list

A theme is one file of colors in `themes/`. To add one, copy a file, change the
colors, and run `theme NAME`. The files in `templates/` say where each color
goes.

## Changing things

The configs in `~` are links into this folder, so edit them as usual, then
commit and push. On another computer, run `git pull && ./install.sh`.

- `config/`: the configs
- `tools.txt`: tool versions and checksums
- `~/.zshrc.local`: settings and secrets for one computer; never committed

If you move this folder, run `./install.sh` again.

## Undo

    ./install.sh --undo

This removes the links, tools and font, and puts the old configs back.

## Credits

The tmux status bar is [tokyo-night-tmux](https://github.com/janoamaral/tokyo-night-tmux)
(license in `config/tmux/status`). nvim colors are applied by
[tokyonight.nvim](https://github.com/folke/tokyonight.nvim). Palettes:
[C B R P N K D](https://github.com/OldJobobo/omarchy-c-b-r-p-n-k-d-theme),
OldWorld, Kanso, Kanagawa, Tokyo Night and Nord.
