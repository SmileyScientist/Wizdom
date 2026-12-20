# Wizdom: Spells for a Wizard’s Life

A free, open-source, browser-based game that teaches life skills through magical doors and practical spells.

## Play locally
Requires Python 3 on the development machine and internet access in the browser for PyScript. From this directory:

```sh
python -m http.server 8000
```

Open http://localhost:8000 in a browser. Do not open index.html directly using file://.

## Tests

```sh
python -m unittest discover -s tests -v
```

## Structure
- `index.html`, `style.css`: browser interface
- `main.py`: browser event handling and progress storage
- `engine.py`: game rules and prerequisites
- `chapters/`: chapter content
- `pyscript.toml`: browser runtime file configuration
- `tests/`: pure Python tests
- `GAME_DESIGN.md`: vision and curriculum
- `DEVELOPMENT_STATUS.md`: status, limitations and roadmap

## Deployment
GitHub Pages can serve the static files from the configured branch/root. No Python server is required in production. Review and test the feature branch before merging into main.

Repository: https://github.com/SmileyScientist/Wizdom

MIT license. Alpha prototype; browser integration still requires verification.
