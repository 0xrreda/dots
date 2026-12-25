#!/usr/bin/env bash
# Sets up the whole terminal for the current user, on any x86_64 Linux distro.
#   ./install.sh          install or update
#   ./install.sh --undo   remove the links and put the old configs back
set -euo pipefail

repo=$(cd "$(dirname "$(readlink -f "$0")")" && pwd)
state=$HOME/.local/state/dots
backup=$state/backup/$(date +%Y%m%d-%H%M%S)
opt=$HOME/.local/opt/dots
bin=$HOME/.local/bin
fonts=$HOME/.local/share/fonts/dots
nvim_data=$HOME/.local/share/nvim
nvim_lock=$repo/config/nvim/lazy-lock.json

# where it goes (in ~) | what it points to
links() {
    cat <<EOF
.zshrc|$repo/config/zsh/.zshrc
.config/kitty/kitty.conf|$repo/config/kitty/kitty.conf
.config/kitty/session.conf|$repo/config/kitty/session.conf
.config/kitty/theme.conf|$state/current/kitty.conf
.config/tmux/tmux.conf|$repo/config/tmux/tmux.conf
.config/tmux/status|$repo/config/tmux/status
.config/nvim|$repo/config/nvim
.config/btop/btop.conf|$repo/config/btop/btop.conf
.config/btop/themes/dots.theme|$state/current/btop.theme
.config/bat/config|$repo/config/bat/config
.config/lazygit/config.yml|$state/current/lazygit.yml
.config/yazi/yazi.toml|$repo/config/yazi/yazi.toml
.config/yazi/keymap.toml|$repo/config/yazi/keymap.toml
.config/yazi/init.lua|$repo/config/yazi/init.lua
.config/yazi/package.toml|$repo/config/yazi/package.toml
.config/yazi/plugins|$repo/config/yazi/plugins
.config/yazi/theme.toml|$state/current/yazi.toml
.local/bin/theme|$repo/bin/theme
EOF
}

say() { printf '\e[1;32m==>\e[0m %s\n' "$*"; }
die() { printf '\e[1;31merror:\e[0m %s\n' "$*" >&2; exit 1; }
has() { command -v "$1" >/dev/null 2>&1; }

# The only things that must come from the distro.
system_packages() {
    local cmd missing=() install
    for cmd in git curl tar xz zsh unzip gcc; do
        has "$cmd" || missing+=("$cmd")
    done
    [[ ${#missing[@]} -eq 0 ]] && return

    if has apt-get; then install="apt-get install -y"; missing=("${missing[@]/#xz/xz-utils}")
    elif has dnf; then install="dnf install -y"
    elif has pacman; then install="pacman -S --needed --noconfirm"
    elif has zypper; then install="zypper install -y"
    elif has xbps-install; then install="xbps-install -y"
    else die "please install these first: ${missing[*]}"
    fi
    if ! has sudo || { [[ ! " $(id -nG) " =~ \ (sudo|wheel|admin|root)\  ]] && ! sudo -n true 2>/dev/null; }; then
        for cmd in git curl tar xz zsh; do
            has "$cmd" || die "ask an administrator to run: $install ${missing[*]}"
        done
        # Python can unpack zip files too.
        has unzip || has python3 || die "ask an administrator to run: $install unzip"
        say "Missing, but the setup still works: ${missing[*]}"
        return
    fi
    say "Installing with sudo: ${missing[*]}"
    if has apt-get; then sudo apt-get update -q; fi
    # shellcheck disable=SC2086
    sudo $install "${missing[@]}" || die "could not install: ${missing[*]}"
}

# download URL SHA256 FILE
download() {
    curl -fsSL --retry 3 -o "$3" "$1" || { echo "download failed: $1" >&2; return 1; }
    echo "$2  $3" | sha256sum --check --quiet >&2 || { echo "wrong checksum: $1" >&2; return 1; }
}

install_tool() {
    local name=$1 version=$2 sha=$3 url=$4 programs=$5
    local dest=$opt/$name-$version tmp program inside
    if [[ ! -d $dest ]]; then
        tmp=$(mktemp -d "$opt/.tmp.XXXXXX")
        download "$url" "$sha" "$tmp/archive" || return 1
        mkdir "$tmp/files"
        case $url in
            *.zip) if has unzip; then unzip -q "$tmp/archive" -d "$tmp/files"
                else python3 -m zipfile -e "$tmp/archive" "$tmp/files"; fi ;;
            *) tar -xf "$tmp/archive" -C "$tmp/files" --no-same-owner ;;
        esac || return 1
        # Many archives have a single top folder; skip it.
        inside=("$tmp"/files/*)
        if [[ ${#inside[@]} -eq 1 && -d ${inside[0]} ]]; then
            mv "${inside[0]}" "$dest"
        else
            mv "$tmp/files" "$dest"
        fi
        rm -rf "$tmp"
    fi
    for program in $programs; do
        [[ -f $dest/$program ]] || { echo "$name: $program is missing" >&2; return 1; }
        chmod +x "$dest/$program"
        link_program "$dest/$program"
    done
}

# Put a program in ~/.local/bin. One that was already there goes to the backup.
link_program() {
    local link
    link=$bin/$(basename "$1")
    if [[ -e $link || -L $link ]] && [[ $(readlink "$link") != "$opt"/* ]]; then
        mkdir -p "$backup/.local/bin"
        mv "$link" "$backup/.local/bin/"
    fi
    ln -sfn "$1" "$link"
}

install_tools() {
    local name version sha url programs pid pids=()
    say "Installing tools in $opt"
    mkdir -p "$opt" "$bin"
    rm -rf "$opt"/.tmp.*
    while IFS='|' read -r name version sha url programs; do
        [[ $name == '#'* ]] && continue
        install_tool "$name" "$version" "$sha" "$url" "$programs" &
        pids+=($!)
    done < "$repo/tools.txt"
    for pid in "${pids[@]}"; do
        wait "$pid" || die "a tool failed to install. Run ./install.sh again."
    done

    # Show kitty in the desktop's app menu.
    local kitty apps=$HOME/.local/share/applications
    kitty=$(dirname "$(dirname "$(readlink -f "$bin/kitty")")")
    mkdir -p "$apps"
    sed -e "s|^Icon=.*|Icon=$kitty/share/icons/hicolor/256x256/apps/kitty.png|" \
        -e "s|^\(Try\)\?Exec=kitty|\1Exec=$bin/kitty|" \
        "$kitty/share/applications/kitty.desktop" > "$apps/kitty.desktop"
}

install_fonts() {
    local sha url file pid pids=()
    mkdir -p "$fonts"
    say "Installing the fonts"
    while IFS='|' read -r _ _ _ sha url; do
        file=$fonts/${url##*/}
        [[ $url != https* || -f $file ]] && continue
        { download "$url" "$sha" "$file.part" && mv "$file.part" "$file"; } &
        pids+=($!)
    done < "$repo/fonts.txt"
    for pid in ${pids[@]+"${pids[@]}"}; do
        wait "$pid" || die "a font failed to download. Run ./install.sh again."
    done
    if has fc-cache; then fc-cache "$fonts"; fi
}

# Remove what an earlier version installed and this one no longer uses.
clean_up() {
    local path name
    for path in "$fonts"/*; do
        grep -q "/${path##*/}$" "$repo/fonts.txt" || rm -f "$path"
    done
    for path in "$opt"/*-[0-9]*; do
        name=${path##*/}
        name=${name%-*}
        grep -q "^$name|" "$repo/tools.txt" || rm -rf "$path"
    done
    rm -rf "$opt"/python*
    rm -f "$state/small"
    # Links that now point to nothing.
    find "$bin" -maxdepth 1 -xtype l -lname "$opt/*" -delete
    find "$HOME/.config" -maxdepth 3 -xtype l -lname "$repo/*" -delete
}

# at_commit FOLDER COMMIT
at_commit() { [[ $(git -C "$1" rev-parse HEAD 2>/dev/null) == "$2" ]]; }

# clone_at URL COMMIT FOLDER
clone_at() {
    at_commit "$3" "$2" && return
    rm -rf "$3"
    git clone -q "$1" "$3"
    git -C "$3" -c advice.detachedHead=false checkout -q "$2"
}

install_tmux_plugins() {
    local name commit url
    say "Installing tmux plugins"
    while read -r name commit url; do
        clone_at "$url" "$commit" "$HOME/.config/tmux/plugins/$name"
    done <<EOF
tpm e261deb1b47614eed3400089ce7197dc68acc4eb https://github.com/tmux-plugins/tpm
tmux-sensible 25cb91f42d020f675bb0a2ce3fbd3a5d96119efa https://github.com/tmux-plugins/tmux-sensible
vim-tmux-navigator e41c431a0c7b7388ae7ba341f01a0d217eb3a432 https://github.com/christoomey/vim-tmux-navigator
tmux-resurrect cff343cf9e81983d3da0c8562b01616f12e8d548 https://github.com/tmux-plugins/tmux-resurrect
tmux-continuum 0698e8f4b17d6454c71bf5212895ec055c578da0 https://github.com/tmux-plugins/tmux-continuum
EOF
}

install_zsh_plugins() {
    say "Installing zsh plugins"
    # zinit stops halfway without a terminal, so start zsh in a hidden tmux.
    rm -f "$state/zsh-ready"
    tmux -L dots-setup -f /dev/null new-session -d \
        "timeout --foreground 180 zsh -ic 'touch $state/zsh-ready'"
    while tmux -L dots-setup has-session 2>/dev/null; do sleep 1; done
    [[ -f $state/zsh-ready ]] || echo "    will finish on first start"
    rm -f "$state/zsh-ready"
}

# The plugins that are not at the commit in the lock file.
wrong_nvim_plugins() {
    local name commit
    sed -n 's/^ *"\([^"]*\)": .*"commit": "\([0-9a-f]*\)".*/\1 \2/p' "$nvim_lock" |
        while read -r name commit; do
            at_commit "$nvim_data/lazy/$name" "$commit" || echo "$name"
        done
}

install_nvim_plugins() {
    local name commit wrong
    say "Installing nvim plugins"
    # nvim downloads the missing plugins at the commits in the lock file. But a
    # plugin that is already there, from an older setup, stays as it is, and its
    # commit is written to the lock file. So remove those first.
    for name in $(wrong_nvim_plugins); do
        rm -rf "$nvim_data/lazy/$name"
        # Languages only work with the version that built them.
        if [[ $name == nvim-treesitter ]]; then rm -rf "$nvim_data"/site/{parser,parser-info,queries}; fi
    done
    commit=$(sed -n 's/.*"lazy.nvim".*"commit": "\([0-9a-f]*\)".*/\1/p' "$nvim_lock")
    clone_at https://github.com/folke/lazy.nvim "$commit" "$nvim_data/lazy/lazy.nvim"

    # Plugins that fail to download disappear from the lock file. Put it back.
    cp "$nvim_lock" "$state/lazy-lock.json"
    nvim --headless "+Lazy! clean" +qa >/dev/null 2>&1 || true
    cp "$state/lazy-lock.json" "$nvim_lock"
    rm "$state/lazy-lock.json"
    mapfile -t wrong < <(wrong_nvim_plugins)
    if [[ ${#wrong[@]} -gt 0 ]]; then echo "    will finish on first start: ${wrong[*]}"; fi
}

# Existing files are moved to a backup folder, never deleted.
link_configs() {
    local path target
    say "Linking configs"
    while IFS='|' read -r path target; do
        if [[ -L $HOME/$path && $(readlink "$HOME/$path") == "$target" ]]; then continue; fi
        if [[ -e $HOME/$path || -L $HOME/$path ]]; then
            mkdir -p "$(dirname "$backup/$path")"
            mv "$HOME/$path" "$backup/$path"
            echo "    saved your old ~/$path"
        fi
        mkdir -p "$(dirname "$HOME/$path")"
        ln -s "$target" "$HOME/$path"
    done < <(links)
    if [[ -d $backup ]]; then echo "    backup: $backup"; fi
}

undo() {
    local path target name saved
    while IFS='|' read -r path target; do
        if [[ -L $HOME/$path && $(readlink "$HOME/$path") == "$target" ]]; then
            rm "$HOME/$path"
        fi
        # Newest backup first.
        while read -r saved; do
            if [[ -e $saved/$path || -L $saved/$path ]] && [[ ! -e $HOME/$path ]]; then
                mkdir -p "$(dirname "$HOME/$path")"
                mv "$saved/$path" "$HOME/$path"
                echo "    restored ~/$path"
                break
            fi
        done < <(printf '%s\n' "$state"/backup/* | sort -r)
    done < <(links)
    for name in "$bin"/*; do
        if [[ -L $name && $(readlink "$name") == "$opt"/* ]]; then rm "$name"; fi
    done
    for saved in "$state"/backup/*/.local/bin/*; do
        name=$bin/$(basename "$saved")
        if [[ -e $saved || -L $saved ]] && [[ ! -e $name ]]; then mv "$saved" "$name"; fi
    done
    if grep -qs "$bin/kitty" ~/.local/share/applications/kitty.desktop; then
        rm ~/.local/share/applications/kitty.desktop
    fi
    # The first line is for light mode, the second for dark mode.
    if [[ -s $state/wallpaper.before ]]; then
        {
            read -r saved && gsettings set org.gnome.desktop.background picture-uri "$saved" || true
            read -r saved && gsettings set org.gnome.desktop.background picture-uri-dark "$saved" || true
        } < "$state/wallpaper.before" 2>/dev/null
        rm "$state/wallpaper.before"
    fi
    rm -rf "$opt" "$fonts"
    say "Undone. Open a new terminal."
}

[[ $(uname -sm) == "Linux x86_64" ]] || die "only x86_64 Linux is supported"
[[ $EUID -ne 0 ]] || die "run this as your normal user, without sudo"
printf '%s\n' "glibc 2.35" "$(getconf GNU_LIBC_VERSION 2>/dev/null)" | sort -VC ||
    die "this needs glibc 2.35 or newer, so at least Ubuntu 22.04, Debian 12 or Fedora 36"

case ${1:-} in
    '') ;;
    --undo) undo; exit ;;
    *) die "unknown option: $1" ;;
esac

system_packages
export PATH=$bin:$PATH
install_tools
install_fonts
install_tmux_plugins
link_configs
clean_up
# Keep the current theme, unless it is no longer in themes/.
theme=$(cat "$state/current/name" 2>/dev/null || true)
[[ -f $repo/themes/$theme.theme ]] || theme=cbrpnkd
"$repo/bin/theme" -t "$theme"

install_zsh_plugins
install_nvim_plugins

say "Done. Open kitty, then type: theme"
