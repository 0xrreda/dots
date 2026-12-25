#!/usr/bin/env bash
# git-status.sh FOLDER: the git part of the status bar

cd "$1" || exit 1
branch=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
[[ -n $branch ]] || exit 0

# Never lock the repo, or a commit made at the same moment fails. `git diff`
# ignores the variable, so it gets a setting too.
export GIT_OPTIONAL_LOCKS=0

source ~/.local/state/dots/current/tmux.sh
RESET="#[fg=${THEME[foreground]},bg=${THEME[background]},nobold,noitalics,nounderscore,nodim]"

# count COLOR ICON NUMBER: shows nothing for 0
count() {
  if [[ $3 -gt 0 ]]; then echo -n "$RESET#[fg=${THEME[$1]},bold]$2 $3 "; fi
}

if git status --porcelain | grep -qE "^(M| M)"; then
  color=bred sign="▒ 󱓎"
  read -r changed insertions deletions < <(git -c diff.autoRefreshIndex=false diff --numstat |
    awk '{ins += $1; del += $2} END {print NR, ins + 0, del + 0}')
elif [[ $(git rev-list --count "@{push}..") -gt 0 ]]; then
  color=red sign="▒ 󰛃"
else
  # Ask the remote every 5 minutes.
  last_fetch=$(stat -c %Y "$(git rev-parse --git-path FETCH_HEAD)")
  if ((EPOCHSECONDS - last_fetch > 300)); then
    git fetch --atomic origin --negotiation-tip=HEAD
  fi
  if [[ -n $(git diff --numstat "$branch" "origin/$branch") ]]; then
    color=magenta sign="▒ 󰛀"
  else
    color=green sign="▒ "
  fi
fi
untracked=$(git ls-files --other --exclude-standard | wc -l)

if [[ ${#branch} -gt 25 ]]; then branch="${branch:0:25}…"; fi
echo "$RESET#[fg=${THEME[$color]},bold]$sign $RESET$branch $(
  count yellow "" "$changed"
  count green "" "$insertions"
  count red "" "$deletions"
  count black "" "$untracked"
)"
