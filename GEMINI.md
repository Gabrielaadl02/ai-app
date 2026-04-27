# Project Overview
A lightweight FastAPI web application featuring a responsive welcome page, "About", and "Contact" sections. The application utilizes Server-Side Rendering (SSR) with Jinja2 and is styled using Vanilla CSS.

- **Backend:** [FastAPI](https://fastapi.tiangolo.com/)
- **Templating:** [Jinja2](https://jinja.palletsprojects.com/)
- **Server:** [Uvicorn](https://www.uvicorn.org/)
- **Testing:** [Pytest](https://docs.pytest.org/) with `httpx`
- **Styling:** Vanilla CSS (Modern Responsive Design)

## Architecture
- `main.py`: Entry point and route definitions.
- `templates/`: HTML templates utilizing Jinja2 inheritance (`base.html`).
- `static/`: Static assets, including the global stylesheet (`style.css`).
- `tests/`: Automated test suite for route verification.

## Building and Running

### Prerequisites
- Python 3.8+
- pip

### Setup
1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

### Running the Application
Start the development server:
```powershell
python main.py
```
The application will be available at [http://127.0.0.1:8000](http://127.0.0.1:8000).

### Running Tests
Execute the automated test suite:
```powershell
python -m pytest
```

## Development Conventions

### Templating
- Use `base.html` for all global layout elements (Navbar, Header, Footer).
- Child templates should use `{% extends "base.html" %}` and define content within `{% block content %}`.

### Routes
- All web routes should return `HTMLResponse` via `templates.TemplateResponse`.
- Use the `request=request` keyword argument in `TemplateResponse` for compatibility with Jinja2 features.

### Styling
- Maintain global styles in `static/css/style.css`.
- Use a mobile-first, responsive approach with flexbox/grid.

### Testing
- Every new route or feature should have a corresponding test in `tests/`.
- Use `FastAPI TestClient` for endpoint verification.
