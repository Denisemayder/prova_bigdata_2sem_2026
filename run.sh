#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

export SPARK_LOCAL_IP=127.0.0.1

python3 "$SCRIPT_DIR/main.py" "$@"
