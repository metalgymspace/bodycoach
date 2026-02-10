# BodyCoach

BodyCoach is a comprehensive fitness management application designed for personal trainers, coaches, and athletes. It provides tools for managing athlete profiles, exercise libraries, training programs, and dietary plans.

## Features

- **Athlete Management**: Track athlete profiles, progress, and goals
- **Exercise Library**: Comprehensive database of exercises with categories and details
- **Training Programs**: Create and manage custom workout plans
- **Diet Planning**: Design nutritional plans tailored to athlete needs
- **Progress Tracking**: Monitor and visualize athlete progress over time
- **Data Export**: Export data in various formats for reporting and analysis
- **Cross-Platform**: Built with Qt/QML for native performance on Windows, macOS, and Linux

## Requirements

- Python 3.8 or higher
- PySide6
- SQLite (included with Python)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/bodycoach.git
cd bodycoach
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
python scripts/seed_db.py
```

5. Run the application:
```bash
python -m app.main
```

## Project Structure

```
bodycoach/
├─ app/ 
│  ├─ init.py
│  ├─ main.py
│  ├─ settings.py
│  ├─ qml/
│  │  ├─ MainWindow.qml
│  │  ├─ AthleteView.qml
│  │  ├─ ExerciseLibrary.qml
│  │  ├─ PlanEditor.qml
│  │  └─ components/
│  │     ├─ AthleteCard.qml
│  │     └─ ExerciseRow.qml
│  ├─ ui/ 
│  │  └─ qml_loader.py
│ ├─ models/
│  │  ├─ init.py
│  │  ├─ athlete.py
│  │  ├─ exercise.py
│  │  ├─ diet.py
│  │  └─ plan.py
│  ├─ services/
│  │  ├─ db.py
│  │  ├─ export_service.py
│  │  ├─ import_service.py
│  │  └─ sync_service.py
│  ├─ controllers/
│  │  ├─ athlete_controller.py
│  │  ├─ exercise_controller.py
│  │  └─ plan_controller.py
│  ├─ repositories/
│  │  ├─ athlete_repo.py
│  │  ├─ exercise_repo.py
│  │  └─ plan_repo.py
│  └─ resources/
│     ├─ icons/
│     └─ themes/
├─ data/
│  ├─ seed/
│  │  ├─ exercises.json
│  │  └─ foods.json
│  └─ app.db
├─ scripts/
│  ├─ seed_db.py
│  └─ build_windows.bat
├─ tests/
│  ├─ test_models.py
│  └─ test_export.py
├─ requirements.txt
├─ pyproject.toml
└─ README.md
```

## Development

To run tests:
```bash
python -m pytest tests/
```

To format code:
```bash
black app/
```

To check for linting errors:
```bash
flake8 app/
```

## Building for Distribution

To create a standalone executable for Windows:
```bash
./scripts/build_windows.bat
```

For other platforms, you can use PyInstaller directly:
```bash
pyinstaller --name BodyCoach --windowed --onedir app/main.py
```

## Contributing

We welcome contributions to BodyCoach! Please read our contributing guidelines before submitting a pull request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.