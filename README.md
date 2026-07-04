# Recipe Search Engine

A Flask web app for discovering recipes by name, ingredient, category, or
cuisine, powered by the free public [TheMealDB](https://www.themealdb.com/api.php)
API — no API key or database required.

## Features

- Search recipes by name (e.g. "pasta", "curry")
- Filter recipes by a single ingredient (e.g. "chicken")
- Browse recipes by category (Dessert, Seafood, Vegetarian, etc.)
- Browse recipes by cuisine/area (Italian, Indian, Mexican, etc.)
- Full recipe detail page with ingredients list, measurements, and instructions
- Embedded YouTube link when a video tutorial is available
- "Surprise Me" button for a random recipe
- Clean, responsive, warm-toned UI

## Tech Stack

- **Backend:** Python, Flask
- **External API:** TheMealDB (free, no key needed)
- **Frontend:** Jinja2 templates, vanilla CSS

## Getting Started

```bash
git clone https://github.com/Reshika2004/recipe-search-engine.git
cd recipe-search-engine

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
python app.py
```

Visit `http://127.0.0.1:5002` in your browser. An internet connection is
required since recipe data is fetched live from TheMealDB.

## Project Structure

```
recipe-search-engine/
├── app.py                 # Flask app and TheMealDB API integration
├── requirements.txt
├── templates/
│   ├── base.html
│   ├── index.html
│   └── recipe_detail.html
└── static/
    └── style.css
```

## Possible Extensions

- Save favorite recipes (requires a database)
- Combine multiple filters (ingredient + cuisine) at once
- Nutrition information via a secondary API
- User-submitted recipes

## License

MIT
