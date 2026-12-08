#!/bin/sh
# install.sh [--all | <name>...] [--force] [--list]
#
# Copies literary/<name>/agent.md to ~/.claude/agents/<name>.md. Writes
# nowhere else. Refuses to overwrite an existing file unless --force,
# printing which names it skipped. POSIX sh, no bashisms.
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DEST_DIR="$HOME/.claude/agents"

# Every literary/<name>/ that has an agent.md, scanned at run time so the
# roster is never hardcoded here.
all_agents() {
    for dir in "$SCRIPT_DIR"/literary/*/; do
        [ -d "$dir" ] || continue
        [ -f "${dir}agent.md" ] || continue
        basename "$dir"
    done
}

validate_name() {
    # Only [A-Za-z0-9_-], and non-empty. Rejects '/' and '..' as a side
    # effect (neither character is in the allowed set) before any path is
    # built from user input.
    case "$1" in
        "")
            return 1
            ;;
        *[!A-Za-z0-9_-]*)
            return 1
            ;;
    esac
    return 0
}

print_list() {
    printf '%-10s %s\n' "AGENT" "SOURCE"
    for name in $(all_agents); do
        printf '%-10s %s\n' "$name" "literary/$name/agent.md"
    done
}

install_one() {
    name="$1"
    force="$2"
    if ! validate_name "$name"; then
        echo "error: invalid agent name '$name' — only [A-Za-z0-9_-] allowed, no / or .." >&2
        return 1
    fi
    src="$SCRIPT_DIR/literary/$name/agent.md"
    if [ ! -f "$src" ]; then
        echo "skip: $name (no such agent — run install.sh --list)" >&2
        return 1
    fi
    dest="$DEST_DIR/$name.md"
    if [ -e "$dest" ] && [ "$force" != "1" ]; then
        echo "skip: $name ($dest already exists — pass --force to overwrite)"
        return 0
    fi
    mkdir -p "$DEST_DIR" "$DEST_DIR/memory/$name"
    cp "$src" "$dest"
    echo "installed: $name -> $dest"
}

force=0
names=""
all=0

for arg in "$@"; do
    case "$arg" in
        --force)
            force=1
            ;;
        --list)
            print_list
            exit 0
            ;;
        --all)
            all=1
            ;;
        -*)
            echo "unknown flag: $arg" >&2
            exit 1
            ;;
        *)
            names="$names $arg"
            ;;
    esac
done

if [ "$all" = "1" ]; then
    names=$(all_agents)
fi

names=$(echo "$names" | tr -s ' \n' ' ')

if [ -z "$(echo "$names" | tr -d ' ')" ]; then
    echo "usage: install.sh [--all | <name>...] [--force]" >&2
    echo "       install.sh --list" >&2
    exit 1
fi

status=0
for name in $names; do
    install_one "$name" "$force" || status=1
done

exit $status
