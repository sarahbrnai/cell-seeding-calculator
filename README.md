
# Cell Seeding Calculator

## Project Overview

The **Cell Seeding Calculator** is a Flask-based web application designed to help researchers plan cell seeding experiments.

The application calculates the required cell suspension and culture medium volumes based on the experimental setup, including plate format, number of wells, target cell count, final volume, and stock cell concentration.

It also includes an interactive Plate Map that allows users to organize and annotate experimental conditions across multiple plates.

## Main Features

### 1. Cell Seeding Calculator

- Supports 6-, 12-, 24-, 48-, and 96-well plates.
- Allows users to specify the number of plates and the number of wells used per plate.
- Calculates the total number of cells required.
- Calculates the cell suspension volume needed from the stock solution.
- Calculates the culture medium volume required.
- Supports optional extra volume to compensate for pipetting losses.
- Supports both µL and mL volume units.
- Displays the final cell concentration in the prepared mixture.
- Includes input validation and error messages.

### 2. Scientific Notation and Pipetting Warning

- Accepts scientific notation for cell concentration inputs (e.g., `1e6` cells/mL).
- Displays a warning when the calculated cell suspension volume is below 1 µL.
- Highlights potential pipetting accuracy limitations.
- The warning is informational and does not indicate a calculation error.

### 3. Interactive Plate Map

The Plate Map helps users organize their experimental layout.

Features include:

- Visual representation of 6-, 12-, 24-, 48-, and 96-well plates.
- Support for multiple plates.
- Ability to assign sample names, treatments, and controls to individual wells.
- Color coding for different experimental groups.
- Editing and clearing individual wells.
- Clearing all annotations from the current plate.
- Automatic saving using browser `localStorage`.
- Synchronization of plate format and number of plates with the calculator.

**Note:** Plate Map annotations are saved locally in the browser. They are not stored on the Flask server and are not automatically synchronized between browsers or devices.

### 4. Calculation Logic and Automated Tests

The calculation logic is separated from the Flask application into `calculations.py`.

Automated tests are implemented using Python's built-in `unittest` framework.

The tests cover:

- Cell and volume calculations.
- Extra volume calculations.
- µL and mL conversions.
- Scientific notation inputs.
- Low-volume pipetting warnings.
- Invalid calculation scenarios.

## Technologies Used

- **Python** – calculation logic and application backend.
- **Flask** – web application framework.
- **HTML** – application structure.
- **CSS** – styling and responsive layout.
- **JavaScript** – interactive Plate Map functionality.
- **localStorage** – saving Plate Map annotations in the browser.
- **unittest** – automated testing of calculation logic.

## Project Structure

```text
Cell-Seeding-Calculator/
│
├── app.py
├── calculations.py
├── requirements.txt
├── README.md
│
├── tests/
│   ├── __init__.py
│   └── test_calculations.py
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd Cell-Seeding-Calculator
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Flask application:

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5001
```

## Running Tests

The calculation logic is tested separately from the Flask application.

To run the automated tests:

```bash
python -m unittest discover -s tests -v
```

The test suite checks the calculation functions and verifies that different input scenarios are handled correctly.

## Future Improvements

Potential future additions include:

- Exporting Plate Map layouts.
- Saving and loading experimental designs.
- Adding additional plate formats.
- Generating a printable experimental layout.
- Integrating image-based cell counting.
