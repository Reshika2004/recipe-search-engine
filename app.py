"""
Recipe Search Engine
A Flask application that searches recipes by name, ingredient, cuisine (area),
or category, using the free public TheMealDB API (no API key required).
"""
import requests
from flask import Flask, render_template, request

app = Flask(__name__)

BASE_URL = "https://www.themealdb.com/api/json/v1/1"


def api_get(path, params=None):
    try:
        resp = requests.get(f"{BASE_URL}/{path}", params=params, timeout=8)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException:
        return None


def get_categories():
    data = api_get("list.php", {"c": "list"})
    if not data or not data.get("meals"):
        return []
    return [m["strCategory"] for m in data["meals"]]


def get_areas():
    data = api_get("list.php", {"a": "list"})
    if not data or not data.get("meals"):
        return []
    return [m["strArea"] for m in data["meals"]]


@app.route("/")
def index():
    query = request.args.get("q", "").strip()
    ingredient = request.args.get("ingredient", "").strip()
    category = request.args.get("category", "").strip()
    area = request.args.get("area", "").strip()

    meals = []
    searched = bool(query or ingredient or category or area)

    if query:
        data = api_get("search.php", {"s": query})
        meals = data.get("meals") or [] if data else []
    elif ingredient:
        data = api_get("filter.php", {"i": ingredient})
        meals = data.get("meals") or [] if data else []
    elif category:
        data = api_get("filter.php", {"c": category})
        meals = data.get("meals") or [] if data else []
    elif area:
        data = api_get("filter.php", {"a": area})
        meals = data.get("meals") or [] if data else []

    return render_template(
        "index.html",
        meals=meals,
        query=query,
        ingredient=ingredient,
        category=category,
        area=area,
        categories=get_categories(),
        areas=get_areas(),
        searched=searched,
    )


@app.route("/recipe/<meal_id>")
def recipe_detail(meal_id):
    data = api_get("lookup.php", {"i": meal_id})
    meal = (data.get("meals") or [None])[0] if data else None
    ingredients = []
    if meal:
        for i in range(1, 21):
            name = meal.get(f"strIngredient{i}")
            measure = meal.get(f"strMeasure{i}")
            if name and name.strip():
                ingredients.append(f"{measure.strip() if measure else ''} {name.strip()}".strip())
    return render_template("recipe_detail.html", meal=meal, ingredients=ingredients)


@app.route("/random")
def random_recipe():
    data = api_get("random.php")
    meal = (data.get("meals") or [None])[0] if data else None
    if meal:
        return recipe_detail(meal["idMeal"])
    return render_template("recipe_detail.html", meal=None, ingredients=[])


if __name__ == "__main__":
    app.run(debug=True, port=5002)
