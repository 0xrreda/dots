# Tools installed for this user only. Missing folders are skipped.
export BUN_INSTALL="$HOME/.bun" PNPM_HOME="$HOME/.local/share/pnpm" NVM_DIR="$HOME/.nvm"
typeset -U path
for dir in "$HOME/.config/herd-lite/bin" "$PNPM_HOME/bin" "$BUN_INSTALL/bin" "$HOME/.cargo/bin" "$HOME/.local/bin"; do
  [ -d "$dir" ] && path=("$dir" $path)
done
unset dir

export EDITOR=nvim VISUAL=nvim
export MANPAGER="sh -c 'col -bx | bat -l man -p'" MANROFFOPT="-c"

# Colors, written by the `theme` command
export STARSHIP_CONFIG="$HOME/.local/state/dots/current/starship.toml"
export FZF_DEFAULT_OPTS="--height 40% --layout=reverse --border"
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

# Completions and snippets, before compinit
zinit light zsh-users/zsh-completions
zinit snippet OMZP::git
zinit snippet OMZP::sudo
zinit snippet OMZP::aws
zinit snippet OMZP::kubectl
zinit snippet OMZP::kubectx
zinit snippet OMZP::command-not-found
zinit snippet OMZP::docker

autoload -Uz compinit && compinit
zinit cdreplay -q

# EDITOR contains "vi", which would switch zsh to vi keys
bindkey -e

# fzf (Ctrl+R history, Ctrl+T files, Alt+C folders), then fzf-tab, which owns Tab
source <(fzf --zsh)
export FZF_CTRL_T_OPTS="--preview 'bat --color=always --style=numbers --line-range=:500 {}'"
export FZF_ALT_C_OPTS="--preview 'eza --tree --level=2 --color=always --icons=always {}'"
zinit light Aloxaf/fzf-tab

ZSH_AUTOSUGGEST_HIGHLIGHT_STYLE="fg=8"
ZSH_AUTOSUGGEST_STRATEGY=(history completion)
zinit light zsh-users/zsh-autosuggestions
zinit light zsh-users/zsh-syntax-highlighting

# Keybindings
bindkey '^p' history-search-backward
bindkey '^n' history-search-forward
bindkey '^[[A' history-search-backward # Up
bindkey '^[OA' history-search-backward
bindkey '^[[B' history-search-forward # Down
bindkey '^[OB' history-search-forward
bindkey '^ ' autosuggest-accept # Ctrl+Space

# History and options
HISTSIZE=10000
HISTFILE=~/.zsh_history
SAVEHIST=$HISTSIZE
setopt append_history share_history hist_reduce_blanks
setopt hist_ignore_space hist_ignore_all_dups hist_save_no_dups hist_find_no_dups
setopt auto_cd interactive_comments no_beep

# Completion styling
zstyle ':completion:*' matcher-list 'm:{a-z}={A-Za-z}'
zstyle ':completion:*' list-colors "${(s.:.)LS_COLORS}"
zstyle ':completion:*' menu no
zstyle ':completion:*:descriptions' format '[%d]'
zstyle ':completion:*:git-checkout:*' sort false
zstyle ':fzf-tab:*' use-fzf-default-opts yes
zstyle ':fzf-tab:*' switch-group '<' '>'
zstyle ':fzf-tab:complete:(cd|__zoxide_z):*' fzf-preview 'eza -1 --color=always --icons=always $realpath'
zstyle ':fzf-tab:complete:(cat|bat|nvim|n|vim|less):*' fzf-preview \
  '[[ -d $realpath ]] && eza -1 --color=always --icons=always $realpath || bat --color=always --style=numbers --line-range=:200 $realpath'

# Aliases
alias ls='eza --long --icons'
alias lt='eza --long --icons --tree --level=2'
alias cat='bat --paging=never'
alias y='yy'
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
