# ~/.local/bin/pomo.sh — a sharp little pomodoro for zsh
# Loaded via:  source ~/.local/bin/pomo.sh   (added to ~/.zshrc)

typeset -gA POMO_MIN=(
  work        60
  short_work  25
  short_break 5
  break       15
)
typeset -ga POMO_ORDER=(work short_work break short_break)

# accent color (ANSI) per mode
typeset -gA POMO_COLOR=(
  work        196   # red    — deep focus
  short_work  208   # orange — quick sprint
  break       46    # green  — breathe
  long_break  39    # blue   — recharge
)

# _pomo_banner <icon> <label> <color> [right-text]
# centered, with rules sized to the content
_pomo_banner() {
  local icon="$1" label="${2//_/ }" color="$3" right="$4"
  local cols=${COLUMNS:-$(tput cols 2>/dev/null || echo 80)}
  local content="$icon  $label"
  [[ -n $right ]] && content+="  ·  $right"
  local w=${#content} pad sp rule
  (( pad = (cols - w) / 2 )); (( pad < 0 )) && pad=0
  sp=$(printf '%*s' "$pad" '')
  rule=$(printf '─%.0s' $(seq "$w"))
  print
  printf '%s\e[38;5;%sm%s\e[0m\n' "$sp" "$color" "$rule"
  if [[ -n $right ]]; then
    printf '%s\e[1;38;5;%sm%s  %s\e[0m  \e[2m·  %s\e[0m\n' \
      "$sp" "$color" "$icon" "$label" "$right"
  else
    printf '%s\e[1;38;5;%sm%s  %s\e[0m\n' "$sp" "$color" "$icon" "$label"
  fi
  printf '%s\e[38;5;%sm%s\e[0m\n' "$sp" "$color" "$rule"
  print
}

_pomo_say() {
  if command -v spd-say >/dev/null 2>&1; then
    spd-say "$1"
  elif command -v say >/dev/null 2>&1; then
    say "$1"
  fi
}

# fzf-powered picker; prints the chosen mode name
_pomo_pick() {
  local line m
  line=$(
    for m in $POMO_ORDER; do
      printf '\e[38;5;%sm●\e[0m  %-12s \e[2m%2s min\e[0m\n' \
        "$POMO_COLOR[$m]" "$m" "$POMO_MIN[$m]"
    done | fzf --ansi --height=40% --reverse --no-info \
               --prompt='pomo ▸ ' --pointer='▶' \
               --header=$'\n  pick a session\n'
  ) || return 1
  # strip leading "● " and take the mode name
  print -r -- "${${line##*● }%% *}"
}

# numbered fallback when fzf is missing
_pomo_pick_plain() {
  local i=1 m choice
  _pomo_banner '▶' 'POMODORO' 244
  for m in $POMO_ORDER; do
    printf '  \e[1m%d\e[0m) \e[38;5;%sm%-12s\e[0m \e[2m%s min\e[0m\n' \
      "$i" "$POMO_COLOR[$m]" "$m" "$POMO_MIN[$m]"
    ((i++))
  done
  print
  read -r "choice?pick a number or name: "
  if [[ $choice == <-> ]]; then
    print -r -- "$POMO_ORDER[$choice]"      # zsh arrays are 1-indexed
  else
    print -r -- "$choice"
  fi
}

# center art read on stdin to the terminal width, painted in <color>
_pomo_center() {
  local color="$1"
  local cols=${COLUMNS:-$(tput cols 2>/dev/null || echo 80)}
  local line max=0 pad sp
  local -a buf
  while IFS= read -r line; do
    buf+=("$line")
    (( ${#line} > max )) && max=${#line}
  done
  (( pad = (cols - max) / 2 )); (( pad < 0 )) && pad=0
  sp=$(printf '%*s' "$pad" '')
  for line in "$buf[@]"; do
    printf '%s\e[1;38;5;%sm%s\e[0m\n' "$sp" "$color" "$line"
  done
}

# themed ASCII art per mode: coffee for breaks, FOCUS for work
_pomo_art() {
  case "$1" in
    *break*)
      cat <<'EOF'
         {
      {   }
       }_{ __{
    .-{   }   }-.
   (   }     {   )
   |`-.._____..-'|
   |             ;--.
   |            (__  \
   |             | )  )
   |             |/  /
   |             /  /
   |            (  /
   \             y'
    `-.._____..-'
EOF
      ;;
    *)
      cat <<'EOF'
███████╗ ██████╗  ██████╗██╗   ██╗███████╗
██╔════╝██╔═══██╗██╔════╝██║   ██║██╔════╝
█████╗  ██║   ██║██║     ██║   ██║███████╗
██╔══╝  ██║   ██║██║     ██║   ██║╚════██║
██║     ╚██████╔╝╚██████╗╚██████╔╝███████║
╚═╝      ╚═════╝  ╚═════╝ ╚═════╝ ╚══════╝
EOF
      ;;
  esac
}

pomo() {
  emulate -L zsh
  local mode="$1" min color ends

  if [[ -z $mode ]]; then
    if command -v fzf >/dev/null 2>&1; then
      mode=$(_pomo_pick) || { print '  cancelled.'; return 1; }
    else
      mode=$(_pomo_pick_plain)
    fi
  fi

  min="$POMO_MIN[$mode]"
  if [[ -z $min ]]; then
    _pomo_banner '✖' "unknown: ${mode:-<empty>}" 196
    print "  modes: ${POMO_ORDER[*]}"
    return 1
  fi

  color="$POMO_COLOR[$mode]"
  ends=$(date -d "+${min} min" +%H:%M 2>/dev/null)

  clear
  print
  _pomo_art "$mode" | _pomo_center "$color"
  _pomo_banner '●' "${mode:u}" "$color" "${min} min   ends ${ends}"

  if command -v timer >/dev/null 2>&1; then
    timer "${min}m"
  else
    sleep "$((min * 60))"
  fi

  _pomo_banner '✔' "${mode:u} COMPLETE" "$color"
  _pomo_say "${mode//_/ } session done"
}
