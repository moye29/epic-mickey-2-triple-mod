#!/bin/sh
# Steam Deck (desktop mode): run in a terminal.
#   ./install_deck.sh [game folder]
# Default game folder below; pass another path if the game is on the SD card.
GAME="${1:-$HOME/.steam/steam/steamapps/common/Disney Epic Mickey 2}"
exec python3 "$(dirname "$0")/install.py" "$GAME"
