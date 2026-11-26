#!/bin/bash

set -e

echo "Starting application build..."

mkdir -p build dist reports

python3 src/app.py > build/app-status.json

cp src/app.py dist/app.py

echo "Build completed successfully."
echo "Build files created in build/ and dist/"
