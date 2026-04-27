# FastAPI Welcome Application

A modern, lightweight web application built with **FastAPI**, featuring a clean user interface, server-side rendering, and automated testing.

## 🚀 Features

- **FastAPI Backend**: High-performance asynchronous Python framework.
- **Jinja2 Templates**: Dynamic HTML rendering with template inheritance.
- **Modern UI**: Clean, responsive design using Vanilla CSS.
- **Full Navigation**: Includes Home, About, and Contact sections.
- **Tested**: Built-in test suite using `pytest` and `httpx`.

## 🛠️ Tech Stack

- **Backend**: Python 3.8+, FastAPI
- **Templates**: Jinja2
- **Styling**: Vanilla CSS
- **Server**: Uvicorn
- **Testing**: Pytest

## 🏁 Getting Started

### Prerequisites

Ensure you have Python installed on your system.

### Installation

1. **Clone the repository** (or navigate to the project folder).
2. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

Start the development server with:
```bash
python main.py
```
Open your browser and navigate to **[http://127.0.0.1:8000](http://127.0.0.1:8000)**.

### Running Tests

To verify the application's functionality, run:
```bash
python -m pytest
```

## 📂 Project Structure

- `main.py`: The application entry point and routing logic.
- `templates/`: Contains HTML files (Base layout + page content).
- `static/css/`: Global styles and responsive design.
- `tests/`: Automated test cases for all endpoints.

## 📝 License

This project is open-source and free to use.
