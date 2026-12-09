"""Every recipe needs real fields, a sane time, and a calorie count that matches its ingredients."""
import json
import sys

RECIPES = json.load(open("recipes.json"))
REQUIRED = ("id", "name", "minutes", "serves", "calories_per_serving", "ingredients")
TOLERANCE = 0.1


def main():
    recipes = RECIPES["recipes"]
    failures = []
    for recipe in recipes:
        rid = recipe.get("id", "recipe without id")
        for key in REQUIRED:
            if not recipe.get(key):
                failures.append(f'{rid}: missing "{key}"')
        if recipe.get("minutes") and not 5 <= recipe["minutes"] <= 180:
            failures.append(f"{rid}: {recipe['minutes']} minutes is outside 5 to 180")
        if recipe.get("ingredients") and recipe.get("serves"):
            total = sum(item["calories"] for item in recipe["ingredients"])
            computed = round(total / recipe["serves"])
            stated = recipe["calories_per_serving"]
            if abs(computed - stated) > stated * TOLERANCE:
                failures.append(f"{rid}: stated {stated} kcal per serving, ingredients add up to {computed}")
        if recipe.get("ingredients") and len(recipe["ingredients"]) < 3:
            failures.append(f"{rid}: fewer than 3 ingredients")

    if failures:
        print("Recipe failures:")
        for failure in failures:
            print(f"- {failure}")
        sys.exit(1)
    print(f"All {len(recipes)} recipes pass the nutrition checks")


if __name__ == "__main__":
    main()
