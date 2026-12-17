CPS 310 Final Project

Recipe & Meal Planner

This project is a recipe and meal planning application developed for CPS 310.

This repository contains the starter code for the CPS 310 final project.

Application Features

The application currently supports:

Loading recipe data from JSON
Listing all recipes
Searching recipes by name
Filtering recipes by category
Viewing recipe details
Loading basic configuration from config.json
Ingredient-based recipe searching
Adding recipes to specific days in a meal plan
Generating a grocery list from the meal plan
Setup

Windows

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

python app.py

macOS

python3 -m venv .venv

source .venv/bin/activate

python3 -m pip install -r requirements.txt

python3 app.py

Run Tests

Windows

python -m pytest -v

macOS

python3 -m pytest -v

Technologies

Python
JSON
Pytest
Git and GitHub
Development Progress

The project has been extended with ingredient-based recipe searching, meal planning for specific days, and grocery list generation.

Expanded automated tests cover the new functionality.

Testing Progress

The test suite currently contains 12 passing tests covering recipe loading, configuration loading, recipe searching, category filtering, ingredient searching, meal planning, and grocery list generation.

Run the tests using:

python -m pytest -v

Development Workflow

Development is organized using Git feature branches, GitHub Issues, meaningful commits, and pull requests.

You are expected to make your own design decisions as you extend the project during the final project.