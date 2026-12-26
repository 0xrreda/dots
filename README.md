# dots

My terminal, the same on every Linux distro: kitty, zsh, tmux, nvim, starship,
fzf, lazygit, btop, yazi, bat, eza, ripgrep and zoxide. One command changes
the colors, the font and the wallpaper, live. The [browser](#browser) follows.

![The six themes, each with two of its wallpapers](preview.jpg)

    git clone https://github.com/0xrreda/dots.git ~/dots
    ~/dots/install.sh

Then open kitty. It needs no `sudo` when the programs below are already there.

Every tool is downloaded into `~/.local` at a fixed version and checked against
its checksum, so it does not matter what the distro ships. `sudo` is only used
if git, curl, tar, xz, unzip, zsh or gcc is missing. Old configs are moved to
`~/.local/state/dots/backup`.

Needs x86_64 and glibc 2.35 or newer: Ubuntu 22.04, Debian 12, Fedora 36, but not
Alpine or NixOS.

## Themes, fonts and wallpapers

    theme                 # menu with a live preview, Tab: themes, fonts, wallpapers
    theme -t [NAME]       # next theme, or NAME
    theme -f [NAME]       # next font, or NAME
    theme -w [NAME]       # next wallpaper of this theme, or NAME
    theme -r              # turn the wallpaper change every 10 minutes off or on
    theme -b              # back to how it was before
    theme -l              # list everything

Flags can be combined: `theme -t dune -f monofur -w`. The font stays
when the theme changes, and each theme remembers its last wallpaper.

| Theme | Mood | Wallpapers |
| --- | --- | --- |
| `cbrpnkd` | rusty industrial cyberpunk | robots, masks and a night city |
| `dune` | spice, sand and blue eyes | dunes on Mars, old paintings and desert sci-fi |
| `edgerunners` | mint, jacket yellow and pink, at night | David, Lucy and Night City |
| `kintsugi` | indigo ink, mended with gold and blue | Japanese prints of broken bowls |
| `navigator` | parchment, brass and sea | old maps, ships and icy seas |
| `oldworld` | calm, dusty colors | old paintings, and dark scenes from horror stories |
| `pequod` | violet ink, bone and lamp light | the white whale and the ship that hunts it |

Fonts: `comic-shanns`, `departure`, `hurmit`, `monofur` and `shure-tech`.

- **Wallpapers** are in `wallpapers/THEME/`. Add or delete pictures there. Some
  are downloaded by `install.sh`: to drop one of those for good, also delete its
  line in `wallpapers.txt`.
- **New theme**: copy a file in `themes/` and change its colors. The files in
  `templates/` say where each color goes.
- **New font**: add it to `fonts.txt`, then run `./install.sh`.

Every 10 minutes the next wallpaper of the theme comes up. This needs systemd. To
change how often, edit `config/systemd/dots-wallpaper.timer` and run
`./install.sh`.

Wallpapers work on GNOME, KDE, sway, Hyprland (with swww or awww), and anywhere
else that has `feh`.

## Browser

![The six themes in the browser](browser/preview.jpg)

Every theme also has a drawn scene for Brave and Helium. Tell the browser once where
to find it:

1. Open `chrome://extensions` and turn on *Developer mode*.
2. Click *Load unpacked* and choose the folder `browser/current`.

From then on, it shows the current theme every time it starts. The folder of a single
theme works too, but then the browser does not follow the `theme` command. Private
windows keep their own look.

Brave has its own pictures on new tabs. To see the scene there, click the gear on a
new tab, then *Background Image* and *Upload from device*, and choose
`browser/THEME/new-tab.png`.

The scenes are drawn by the Python code in `browser/draw/`. After a change, run
`python3 browser/draw/make.py` and then `theme -t THEME`. A theme without a folder
in `browser/` leaves the browser as it is.

## nvim

Set up for Python: `ty` completes and checks types, `ruff` finds mistakes and
formats on save. Colors for another language are installed the first time you
open a file of it.

## Changing things

The configs in `~` are links into this folder, so edit them as usual, then
commit and push. On another computer, run `git pull && ./install.sh`.

- `config/`: the configs
- `tools.txt`, `fonts.txt`, `wallpapers.txt`: what to download, with checksums
- `~/.zshrc.local`, `~/.config/kitty/local.conf`: settings for one computer;
  never committed

If you move this folder, run `./install.sh` again, and load `browser/current` in the
browser again.

## Undo

    ./install.sh --undo

This removes the links, tools and fonts, and puts the old configs back. The old
wallpaper comes back too, but only on GNOME. The browser keeps its theme until you
reset it in its settings, under Appearance.

## Credits

The tmux status bar is [tokyo-night-tmux](https://github.com/janoamaral/tokyo-night-tmux)
(license in `config/tmux/status`). nvim colors are applied by
[tokyonight.nvim](https://github.com/folke/tokyonight.nvim).

- Palettes: OldWorld by dgox16, [Kintsugi](https://github.com/Devis99/omarchy-kintsugi-theme)
  and [Pequod](https://github.com/Devis99/omarchy-pequod-theme) by Devis99, and
  C B R P N K D, Dune and The Navigator, adapted from
  [OldJobobo's Omarchy themes](https://github.com/OldJobobo). The Navigator is
  based on Lost Century by [surrealember](https://lospec.com/surrealember).
- Thirty wallpapers come from OldJobobo and Devis99 too:
  [which ones, and their license](wallpapers/LICENSE.md) (MIT).
- The first three `navigator` wallpapers belong to
  [The Navigator](https://github.com/OldJobobo/omarchy-the-navigator-theme), which
  has no license. So they are not in this repo: `install.sh` downloads them from
  there.
- `edgerunners` is a fan theme for the anime Cyberpunk: Edgerunners by CD PROJEKT RED
  and Studio Trigger. Its browser scene is drawn for this repo. Its wallpapers come from
  the anime, the game and other fans. They belong to their makers, so they are not in
  this repo: `install.sh` downloads them from the addresses in
  [wallpapers.txt](wallpapers.txt).
- The first four `oldworld` wallpapers are paintings from the
  [Cleveland Museum of Art](https://www.clevelandart.org/open-access) (CC0),
  cropped and tinted: Heade, Church, Inness and Ruisdael, in the order of the
  files.
- These old works are in the public domain, cropped and most of them recolored:
  - [`isle-of-the-dead`](https://commons.wikimedia.org/wiki/File:Arnold_B%C3%B6cklin_-_Die_Toteninsel_III_(Alte_Nationalgalerie,_Berlin).jpg) by Böcklin
  - [`ninth-wave`](https://commons.wikimedia.org/wiki/File:Hovhannes_Aivazovsky_-_The_Ninth_Wave_-_Google_Art_Project.jpg) by Aivazovsky
  - [`golden-castle`](https://commons.wikimedia.org/wiki/File:Theodor_Kittelsen_-_Far,_far_away_Soria_Moria_Palace_shimmered_like_Gold_-_Google_Art_Project.jpg) by Kittelsen
  - [`giant-sphere`](https://commons.wikimedia.org/wiki/File:A_Newton_-_%C3%A9l%C3%A9vation_perspective_-_projet_n%C2%B0_14_-_planche_n%C2%B0_6_-_dessin_-_Boull%C3%A9e_(sig.)_-_btv1b531645749.jpg) by Boullée
  - [`lion-and-sun`](https://commons.wikimedia.org/wiki/File:G%C3%A9r%C3%B4me,_Jean-L%C3%A9on;_The_Two_Majesties_(Les_Deux_Majest%C3%A9s);_1883.jpg) by Gérôme
  - [`red-sunset`](https://commons.wikimedia.org/wiki/File:Red_Sunset_on_the_Dnieper_MET_DT2557.jpg) by Kuindzhi
- So are these, all in `navigator`, cropped and some of them cleaned or recolored:
  - [`iceland`](https://commons.wikimedia.org/wiki/File:1591_map_of_Iceland_by_Abraham_Ortelius.jpg) and [`magellans-ship`](https://commons.wikimedia.org/wiki/File:Abraham_Ortelius_-_Maris_Pacifici_(c_1589).jpg) by Ortelius
  - [`eight-bells`](https://commons.wikimedia.org/wiki/File:Winslow_Homer_-_Eight_Bells,_1887_(NGA).jpg) by Homer
  - [`north-pole`](https://commons.wikimedia.org/wiki/File:Septentrionalium_terrarum_descriptio_11-c.170-1595-r.png) by Mercator
  - [`caught-in-ice`](https://commons.wikimedia.org/wiki/File:Aurora_Borealis_by_Frederic_Edwin_Church.jpg) and [`icebergs`](https://commons.wikimedia.org/wiki/File:The_Icebergs_(Frederic_Edwin_Church),_1861_(color).jpg) by Church
  - [`taira-ghosts`](https://commons.wikimedia.org/wiki/File:MET_DP149159.jpg) by Kuniyoshi
  - [`nocturne`](https://commons.wikimedia.org/wiki/File:James_McNeill_Whistler_-_Nocturne-_Blue_and_Gold--Southampton_Water_-_Google_Art_Project.jpg) by Whistler
  - [`northern-seas`](https://commons.wikimedia.org/wiki/File:Carta_Marina.jpeg) by Olaus Magnus
  - [`inner-earth`](https://commons.wikimedia.org/wiki/File:Mundus_subterraneus_-_in_XII_libros_digestus_-_DPLA_-_989600aa8c1f9e58bcb4bf50ed650434_(page_46).jpg) by Kircher
- `star-laser` is a photo by [ESO](https://www.eso.org/public/images/dsc_2983-final/)
  ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), cropped and with a
  little more contrast and color.
- The Mars dunes were photographed from orbit by
  [HiRISE](https://www.uahirise.org) (NASA/JPL-Caltech/University of Arizona).
- Fonts come from [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) and
  [Departure Mono](https://github.com/rektdeckard/departure-mono).
