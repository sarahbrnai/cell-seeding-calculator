# Cell Seeding Calculator

## Project Overview

The **Cell Seeding Calculator** is a Python-based web application built with Flask to help researchers plan cell seeding experiments.

The application calculates the number of cells and the required volumes of cell suspension and culture medium based on experimental parameters. It also includes an interactive plate map for organizing and documenting the contents of each well.

## Main Features

### 1. Cell Seeding Calculator
- Select a plate format: 6-, 12-, 24-, 48-, or 96-well plate.
- Specify the number of plates.
- Choose the number of wells to seed per plate.
- Enter the target number of cells per well.
- Set the final volume per well.
- Enter the stock cell suspension concentration.
- Include an extra volume percentage to account for pipetting losses.
- Automatically calculate:
  - Total number of wells.
  - Total number of cells required.
  - Total cell suspension volume.
  - Required culture medium volume.
  - Final cell concentration.

### 2. Interactive Plate Map

The Plate Map allows users to visually organize and document their experimental plates.

- Supports 6-, 12-, 24-, 48-, and 96-well plate formats.
- Displays a visual layout of the selected plate.
- Click on individual wells to add or edit descriptions.
- Assign different colors to wells to distinguish experimental groups.
- Organize multiple plates using separate plate tabs.
- Clear individual wells or an entire plate.
- Automatically synchronizes the plate format and number of plates with the calculator.
- Saves plate annotations in the browser using local storage.

### 3. Input Validation
- Checks that numerical inputs are valid and positive where required.
- Prevents selecting more wells than the plate capacity.
- Displays error messages for invalid inputs.

### 4. User Interface
- Clean and responsive design.
- Easy-to-use calculator and interactive plate layout.
- Calculate and Reset functionality.

## Technologies Used

- **Python** – calculation logic.
- **Flask** – web application framework.
- **HTML** – application structure.
- **CSS** – styling and responsive layout.
- **JavaScript** – interactive plate map and browser-side data storage.

## Project Structure

```text
Cell-Seeding-Calculator/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone <repository-url>
cd Cell-Seeding-Calculator
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open the application

Open your browser and navigate to:

```text
http://127.0.0.1:5001
```

## Notes

- Plate Map annotations are saved locally in the browser and are not stored on the Flask server.
- Clearing browser storage or using a different browser may remove or hide saved plate annotations.
- Always verify calculated values and experimental parameters before preparing cells for an experiment.
