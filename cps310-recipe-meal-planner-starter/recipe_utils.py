"""Utility functions for the Recipe & Meal Planner."""

import json


def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if recipe["category"].lower() == category
    ]
def search_by_ingredient(recipes, ingredient_name):
    """Return recipes that contain the requested ingredient."""
    ingredient_name = ingredient_name.lower().strip()

    return [
        recipe
        for recipe in recipes
        if any(
            ingredient_name in ingredient["name"].lower()
            for ingredient in recipe["ingredients"]
        )
    ]
def add_meal_to_plan(meal_plan, day, recipe_name):
    """Add a recipe to a specific day in the meal plan."""
    meal_plan[day] = recipe_name
    return meal_plan

def generate_grocery_list(meal_plan, recipes):
    """Generate a grocery list from the planned meals."""
    grocery_list = {}

    for recipe_name in meal_plan.values():
        for recipe in recipes:
            if recipe["name"].lower() == recipe_name.lower():
                for ingredient in recipe["ingredients"]:
                    name = ingredient["name"]
                    quantity = ingredient["quantity"]
                    unit = ingredient["unit"]

                    key = (name.lower(), unit.lower())

                    if key in grocery_list:
                        grocery_list[key]["quantity"] += quantity
                    else:
                        grocery_list[key] = {
                            "name": name,
                            "quantity": quantity,
                            "unit": unit
                        }

    return list(grocery_list.values())
