CPS 310 Final Project — Recipe & Meal Planner Reflection

## Project Summary

My project is a Recipe & Meal Planner application built with Python. It allows users to search for recipes, organize meals, and generate a grocery list.

The three selected features were recipe search and category filtering, ingredient-based recipe searching, and weekly meal planning. I also worked on generating a grocery list from the meal plan.

## Most Difficult Feature

Weekly meal planning was one of the most challenging features because it required organizing recipes by specific days and updating the meal plan correctly. I had to make sure the application stored the selected day and recipe name properly.

## GitHub Issues

I created three GitHub Issues to organize my planned work:

Issue #1: Implement recipe search and category filtering.
Issue #2: Add and expand tests for recipe management.
Issue #3: Implement weekly meal planning.
Using Issues helped me divide the project into smaller tasks and keep track of my progress.

## Git Branches and Pull Requests

I used feature branches to organize my development work, including feature-meal-planning. I pushed changes to GitHub and used pull requests to contribute changes to the project. My ingredient-search work was also merged into the project.

## Meaningful Commit

One meaningful commit was 6f4aa9f - Add meal planning and ingredient search tests.

This commit added tests for ingredient searching and meal planning, helping verify that the new functionality worked as expected.

## Tests Added

I expanded the test suite to cover ingredient-based recipe searching, case-insensitive ingredient searching, and adding meals to different days. I also added a grocery-list test.

The test suite passed with 12 tests passing when I ran python -m pytest -v.

## Testing Mistake or Curveball

One challenge was making sure the new functions and tests used the correct arguments and data structures. I learned that a test can fail when the function call does not match the function definition, even if the general idea of the feature is correct. I used the test output to identify and correct problems.

## Regression Testing

I reran the existing tests after adding new functionality. This helped check that the original recipe features continued to work while I added ingredient searching and meal-planning features. The final test run I completed showed 12 passing tests.

## Docker

I did not complete the Docker installation and container execution during this project. To complete this step, I would install Docker Desktop, make sure it is running, and use the project’s Dockerfile to build an image with docker build -t recipe-meal-planner .. I would then run the application with docker run -it --rm recipe-meal-planner.

## Docker Challenge

The main challenge was not completing the Docker setup on my computer. I learned that Docker is useful because it packages an application and its dependencies so another developer can run it in a consistent environment. I would verify the Dockerfile and test the container before considering this requirement complete.

## Continuous Integration

I created a GitHub Actions workflow in .github/workflows/ci.yml intended to run the Python tests automatically when code is pushed or a pull request is opened. The workflow was designed to check out the repository, set up Python 3.12, install dependencies, and run pytest.

## CI Challenge
My GitHub Actions workflow initially failed because of YAML formatting issues and an incorrect working directory. I reviewed the error messages and corrected the workflow by setting the working directory to the project folder, where the requirements.txt file is located. After committing and pushing the correction, I reran the workflow. The latest run completed successfully, and the Python tests passed.


## AI Suggestion I Accepted

I used AI assistance to help understand Python errors, organize functions, and develop tests. I reviewed the suggested code and ran the application and pytest to check whether the changes worked. I did not rely only on the suggested code; I used the test results to verify it.

## AI Suggestion I Changed or Rejected

Some suggested steps did not match my actual project setup or the requirements I needed to complete. I learned to check the assignment instructions and existing code before applying a suggestion. I also corrected code when errors appeared instead of assuming the first suggestion was correct.

## Security and Privacy

I reviewed the project for security and privacy risks. I checked that config.json contains only application settings and no passwords or API keys. I updated .gitignore to exclude .env, .venv, Python cache folders, and compiled Python files. I also checked the application code for obvious hardcoded credentials. These steps help prevent private information and unnecessary files from being committed to GitHub.


## Handoff and Self-Assessment

The README explains the purpose of the Recipe & Meal Planner, its features, setup instructions, how to run the application, and how to run the tests. I also documented the development progress.

I am proud that I expanded the application, added tests, and used GitHub Issues, branches, commits, and pull requests to organize my work. I also learned that testing, Docker, and continuous integration are important parts of developing reliable software. My main unfinished areas are successful Docker execution and a passing GitHub Actions workflow. If I had more time, I would complete those steps, improve edge-case testing, and verify the final application from a clean setup.