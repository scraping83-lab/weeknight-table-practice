"""Render the recipe page from recipes.json into the site template."""
import json
from pathlib import Path
from string import Template

RECIPES = json.load(open("recipes.json"))
SITE = Path("site")
PAGE = Template(Path("templates/recipes.html").read_text())


def card(item):
    ingredients = "".join("<li>" + entry["item"] + "</li>" for entry in item["ingredients"])
    return ('<div class="recipe" data-name="' + item["name"] + '" data-id="' + item["id"] + '" data-minutes="' + str(item["minutes"]) + '">'
            '<span class="tag">' + item["tag"] + '</span><h3>' + item["name"] + '</h3>'
            '<div class="badges"><span class="badge">' + str(item["minutes"]) + ' min</span>'
            '<span class="badge">serves ' + str(item["serves"]) + '</span>'
            '<span class="badge">' + str(item["calories_per_serving"]) + ' kcal</span></div>'
            '<ul>' + ingredients + '</ul></div>')


def main():
    cards = "".join(card(item) for item in RECIPES["recipes"])
    site = RECIPES["site"]
    body = ("<h1>" + site + '</h1>'
            '<p class="lead">' + str(len(RECIPES["recipes"])) + ' weeknight recipes with honest calorie counts.</p>'
            '<div class="tools"><input id="search" type="search" placeholder="Search recipes">'
            '<button id="quick">Under 30 minutes</button></div>'
            '<div class="grid">' + cards + '</div>')
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(PAGE.substitute(body=body, site=site))
    page = (SITE / "index.html").read_text()
    missing = [item["id"] for item in RECIPES["recipes"] if item["id"] not in page]
    if missing:
        raise SystemExit("Recipe page is missing recipes: " + ", ".join(missing))
    print("Built the recipe page: " + str(len(RECIPES["recipes"])) + " recipes")


if __name__ == "__main__":
    main()
