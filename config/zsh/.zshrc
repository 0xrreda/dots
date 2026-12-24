# Tools installed for this user only. Missing folders are skipped.
export BUN_INSTALL="$HOME/.bun" PNPM_HOME="$HOME/.local/share/pnpm" NVM_DIR="$HOME/.nvm"
typeset -U path
for dir in "$HOME/.config/herd-lite/bin" "$PNPM_HOME/bin" "$BUN_INSTALL/bin" "$HOME/.cargo/bin" "$HOME/.local/bin"; do
  [ -d "$dir" ] && path=("$dir" $path)
done
unset dir

# Colors, written by the `theme` command
export STARSHIP_CONFIG="$HOME/.local/state/dots/current/starship.toml"
export FZF_DEFAULT_OPTS_FILE="$HOME/.local/state/dots/current/fzf"

# Set the directory we want to store zinit and plugins
ZINIT_HOME="${XDG_DATA_HOME:-${HOME}/.local/share}/zinit/zinit.git"

# Download Zinit, if it's not there yet
if [ ! -d "$ZINIT_HOME" ]; then
   mkdir -p "$(dirname $ZINIT_HOME)"
   git clone https://github.com/zdharma-continuum/zinit.git "$ZINIT_HOME"
fi

# Source/Load zinit
source "${ZINIT_HOME}/zinit.zsh"

# Add in StarShip
eval "$(starship init zsh)"

# Add in zsh plugins
zinit light zsh-users/zsh-syntax-highlighting
zinit light zsh-users/zsh-completions
zinit light zsh-users/zsh-autosuggestions
zinit light Aloxaf/fzf-tab

# Add in snippets
zinit snippet OMZP::git
zinit snippet OMZP::sudo
zinit snippet OMZP::aws
zinit snippet OMZP::kubectl
zinit snippet OMZP::kubectx
zinit snippet OMZP::command-not-found
zinit snippet OMZP::docker

# Load completions
autoload -Uz compinit && compinit

zinit cdreplay -q

# Keybindings
bindkey '^p' history-search-backward
bindkey '^n' history-search-forward

# History
HISTSIZE=5000
HISTFILE=~/.zsh_history
SAVEHIST=$HISTSIZE
HISTDUP=erase
setopt appendhistory
setopt sharehistory
setopt hist_ignore_space
setopt hist_ignore_all_dups
setopt hist_save_no_dups
setopt hist_ignore_dups
setopt hist_find_no_dups

zstyle ':fzf-tab:*' use-fzf-default-opts yes

# Completion styling
zstyle ':completion:*' matcher-list 'm:{a-z}={A-Za-z}'
zstyle ':completion:*' list-colors "${(s.:.)LS_COLORS}"
zstyle ':completion:*' menu no
zstyle ':fzf-tab:complete:cd:*' fzf-preview 'ls --color $realpath'
zstyle ':fzf-tab:complete:__zoxide_z:*' fzf-preview 'ls --color $realpath'

# Aliases
alias ls='eza --long --icons'
alias c='clear'
alias lzg='lazygit'
[ -d ~/www/lazydocker ] && alias lzd='go run $HOME/www/lazydocker/main.go'
alias pf="fzf --preview 'bat --style=numbers --color=always {}'"
alias n='nvim'

kitty-reload() {
    kill -SIGUSR1 $(pidof kitty)
}

kitty-transparency() {
    echo "Do you want to enable transparent background? (y/n, default: n): "
    read -r transparency

    transparency="${transparency:-n}"

    if [[ "$transparency" =~ ^[Yy]$ ]]; then
        kitten @ set-background-opacity 0.95
    else
        kitten @ set-background-opacity 1
    fi
}

function yy() {
	local tmp="$(mktemp -t "yazi-cwd.XXXXXX")"
	yazi "$@" --cwd-file="$tmp"
	if cwd="$(<"$tmp")" && [ -n "$cwd" ] && [ "$cwd" != "$PWD" ]; then
		builtin cd -- "$cwd"
	fi
	rm -f -- "$tmp"
}

grun() {
  if [[ $# -eq 0 ]]; then
    echo "Usage: grun <file1[.c]> [file2[.c] ...]"
    return 1
  fi

  local sources=()
  for arg in "$@"; do
    [[ "$arg" != *.c ]] && arg="${arg}.c"
    if [[ ! -f "$arg" ]]; then
      echo "File not found: $arg"
      return 1
    fi
    sources+=("$arg")
  done

  local first_base="${sources[1]##*/}"
  first_base="${first_base%.c}"
  local output="out/${first_base}"

  mkdir -p out
  gcc "${sources[@]}" -o "$output" && "$output"
}

# Loaded only where they are installed
[ -s "$BUN_INSTALL/_bun" ] && source "$BUN_INSTALL/_bun"
[ -s "$HOME/.config/envman/load.sh" ] && source "$HOME/.config/envman/load.sh"
[ -s "$NVM_DIR/nvm.sh" ] && source "$NVM_DIR/nvm.sh"
[ -s "$NVM_DIR/bash_completion" ] && source "$NVM_DIR/bash_completion"
[ -d "$HOME/.config/herd-lite/bin" ] && export PHP_INI_SCAN_DIR="$HOME/.config/herd-lite/bin:$PHP_INI_SCAN_DIR"

# pomodoro timer
source ~/.config/zsh/pomo.sh

# Settings and secrets for this computer only; never committed
[ -f ~/.zshrc.local ] && source ~/.zshrc.local

# Keep zoxide after everything else
eval "$(zoxide init --cmd cd zsh)"

# Start with a clean exit status, so the first prompt is not red
true
