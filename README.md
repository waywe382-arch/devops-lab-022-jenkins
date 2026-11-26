# Lab 022 - Advanced Jenkins Pipelines

## Project Overview

A Python application used to demonstrate advanced Jenkins
Declarative Pipelines and Pipeline-as-Code.

## Features

- Environment-based configuration
- Version-based configuration
- Python unit testing
- Automated build process
- Parallel validation
- Conditional pipeline stages
- Build artifact generation
- Deployment simulation

## Project Structure

- src/: Application source code
- tests/: Unit tests
- scripts/: Build scripts
- build/: Generated build output
- dist/: Distribution files
- reports/: Build reports

## Run Application

python3 src/app.py

## Run Tests

python3 -m unittest discover -s tests -v

## Run Build

./scripts/build.sh
