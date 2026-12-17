#!/usr/bin/env bash
# Shared Docker wrapper for hpretl/iic-osic-tools.
# Ref: https://github.com/iic-jku/IIC-OSIC-TOOLS

set -u

# The original 2026.04 image remains preferred. The user authorized this exact
# local 2026.02 image as a fallback when the original is absent. Never pull.
LOCKED_IMAGE_REF="hpretl/iic-osic-tools@sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85"
LOCKED_IMAGE_ID="sha256:2a37a0e0ed9ed562448e574ec3d5380b4803538f36ba025fc75cc1f9cf937c85"
LOCAL_IMAGE_ID="sha256:4c2b983682979102ac923b89054717256e6c1f6073e63f2ba4ed6453b4bee7ac"

if ! command -v docker >/dev/null 2>&1 || ! docker info >/dev/null 2>&1; then
    echo "Docker is unavailable. Start Docker Desktop/WSL integration and retry." >&2
    exit 1
fi
if docker image inspect "$LOCKED_IMAGE_REF" >/dev/null 2>&1; then
    IMAGE_REF="$LOCKED_IMAGE_REF"
    echo "EDA image: locked 2026.04 ($LOCKED_IMAGE_ID)" >&2
elif docker image inspect "$LOCKED_IMAGE_ID" >/dev/null 2>&1; then
    IMAGE_REF="$LOCKED_IMAGE_ID"
    echo "EDA image: locked 2026.04 ($LOCKED_IMAGE_ID)" >&2
elif docker image inspect "$LOCAL_IMAGE_ID" >/dev/null 2>&1; then
    IMAGE_REF="$LOCAL_IMAGE_ID"
    echo "EDA image: local 2026.02 ($LOCAL_IMAGE_ID); different from locked 2026.04" >&2
else
    echo "No authorized EDA image is installed: locked 2026.04 or local 2026.02." >&2
    echo "No image was pulled. See docs/local_machine_setup.md." >&2
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJ_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

GUI_MODE=0
if [ "${1:-}" = "--gui" ]; then
    GUI_MODE=1
    shift
fi

if [ "$#" -eq 0 ] && [ "$GUI_MODE" -eq 0 ]; then
    echo "Usage: $0 [--gui] <command>" >&2
    exit 2
fi

DOCKER_ARGS=(
    --rm
    --pull=never
    --user "$(id -u):$(id -g)"
    -v "$PROJ_ROOT:/foss/designs"
    -w /foss/designs
    -e IIC_OSIC_TOOLS_QUIET=1
    -e PDK=sky130A
    -e PDK_ROOT=/foss/pdks
    -e PDKPATH=/foss/pdks/sky130A
    -e STD_CELL_LIBRARY=sky130_fd_sc_hd
    -e SPICE_USERINIT_DIR=/foss/pdks/sky130A/libs.tech/ngspice
    -e SPICE_SCRIPTS=/foss/pdks/sky130A/libs.tech/ngspice
    -e KLAYOUT_PATH=/foss/pdks/sky130A/libs.tech/klayout
    -e XSCHEM_USER_LIBRARY_PATH=/foss/designs/schematic:/foss/designs
)

if [ "$GUI_MODE" -eq 1 ]; then
    if [ -n "${DISPLAY:-}" ]; then
        DOCKER_ARGS+=(-e "DISPLAY=$DISPLAY")
    fi
    # Do not forward host XDG_RUNTIME_DIR (/run/user/1000) unless mounted;
    # /headless/.bashrc creates writable /tmp/runtime-default when unset.
    if [ -d /tmp/.X11-unix ]; then
        DOCKER_ARGS+=(-v /tmp/.X11-unix:/tmp/.X11-unix)
    fi
    if [ -d /mnt/wslg ]; then
        DOCKER_ARGS+=(-v /mnt/wslg:/mnt/wslg)
    fi
    if [ "$#" -eq 0 ]; then
        exec docker run -it "${DOCKER_ARGS[@]}" "$IMAGE_REF" --wait
    fi
fi

# Note: /dockerstartup/scripts/ui_startup.sh sources /headless/.bashrc which resets PDK to ihp-sg13g2.
# Re-export sky130A variables inside the inner shell before executing the command.
INNER_PRELUDE='
export PDK=sky130A
export PDK_ROOT=/foss/pdks
export PDKPATH="$PDK_ROOT/$PDK"
export STD_CELL_LIBRARY=sky130_fd_sc_hd
export SPICE_USERINIT_DIR="$PDKPATH/libs.tech/ngspice"
export SPICE_SCRIPTS="$PDKPATH/libs.tech/ngspice"
export KLAYOUT_PATH="$PDKPATH/libs.tech/klayout"
export XSCHEM_USER_LIBRARY_PATH="/foss/designs/schematic:/foss/designs"
'

if [ "$#" -eq 1 ]; then
    exec docker run "${DOCKER_ARGS[@]}" "$IMAGE_REF" --skip /bin/bash -c "${INNER_PRELUDE}eval \"\$1\"" _ "$1"
else
    exec docker run "${DOCKER_ARGS[@]}" "$IMAGE_REF" --skip /bin/bash -c "${INNER_PRELUDE}exec \"\$@\"" _ "$@"
fi
