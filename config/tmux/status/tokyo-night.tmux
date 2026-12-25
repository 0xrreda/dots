#!/usr/bin/env bash
# +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# title      Tokyo Night                                              +
# version    1.0.0                                                    +
# repository https://github.com/logico-dev/tokyo-night-tmux           +
# author     Lógico                                                   +
# email      hi@logico.com.ar                                         +
# +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

source ~/.local/state/dots/current/tmux.sh

tmux set -g status-left-length 80
tmux set -g status-right-length 150

RESET="#[fg=${THEME[foreground]},bg=${THEME[background]},nobold,noitalics,nounderscore,nodim]"
# Highlight colors
tmux set -g mode-style "fg=${THEME[bgreen]},bg=${THEME[bblack]}"

tmux set -g message-style "bg=${THEME[blue]},fg=${THEME[bblack]}"
tmux set -g message-command-style "fg=${THEME[blue]},bg=${THEME[bblack]}"

tmux set -g pane-border-style "fg=${THEME[bblack]}"
tmux set -g pane-active-border-style "fg=${THEME[blue]}"
tmux set -g pane-border-status off

tmux set -g status-style bg="${THEME[background]}"
tmux set -g popup-border-style "fg=${THEME[blue]}"

# Every digit of a window or pane number becomes an icon.
dsquare="s/0/󰎢 /;s/1/󰎥 /;s/2/󰎨 /;s/3/󰎫 /;s/4/󰎲 /;s/5/󰎯 /;s/6/󰎴 /;s/7/󰎷 /;s/8/󰎺 /;s/9/󰎽 /"
hsquare="s/0/󰎣 /;s/1/󰎦 /;s/2/󰎩 /;s/3/󰎬 /;s/4/󰎮 /;s/5/󰎰 /;s/6/󰎵 /;s/7/󰎸 /;s/8/󰎻 /;s/9/󰎾 /"
window_number="#{$dsquare:window_index}"
custom_pane="#{$hsquare:pane_index}"
zoom_number="#{$dsquare:pane_index}"

current_path="#[fg=blue,bg=default]░  #[fg=brightwhite,nobold,noitalics,nounderscore,nodim]#{s,^$HOME$,~,;s,^$HOME/,~/,:pane_current_path} "
git_status="#(~/.config/tmux/status/git-status.sh #{q:pane_current_path})"
date_and_time="$RESET#[fg=${THEME[foreground]},bg=${THEME[bblack]}] %Y-%m-%d ❬ %H:%M "

#+--- Bars LEFT ---+
# Session name
tmux set -g status-left "#[fg=${THEME[bblack]},bg=${THEME[blue]},bold] #{?client_prefix,󰠠 ,#[dim]󰤂 }#[bold,nodim]#S "

#+--- Windows ---+
# Focus
tmux set -g window-status-current-format "$RESET#[fg=${THEME[green]},bg=${THEME[bblack]}] #{?#{==:#{pane_current_command},ssh},󰣀 ,  }#[fg=${THEME[foreground]},bold,nodim]$window_number#W#[nobold]#{?window_zoomed_flag, $zoom_number, $custom_pane}#{?window_last_flag, , }"
# Unfocused
tmux set -g window-status-format "$RESET#[fg=${THEME[foreground]}] #{?#{==:#{pane_current_command},ssh},󰣀 ,  }${RESET}$window_number#W#[nobold,dim]#{?window_zoomed_flag, $zoom_number, $custom_pane}#[fg=${THEME[yellow]}]#{?window_last_flag,󰁯  , }"

#+--- Bars RIGHT ---+
tmux set -g status-right "$current_path$git_status$date_and_time"
tmux set -g window-status-separator ""
