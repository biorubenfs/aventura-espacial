#!/usr/bin/env bash
# Lanza el juego con el Godot incluido en .tools/
cd "$(dirname "$0")" && exec ./.tools/godot --path . "$@"
