# Cell Seeding Calculator

A web-based laboratory tool for calculating cell seeding volumes and organizing plate layouts. Built with Python and Flask, with a clean and responsive interface.
This project was developed as a practical laboratory tool to simplify cell seeding calculations, improve experiment organization, and reduce manual calculation errors.

## Features

### 1. Cell Seeding Calculator
- Supports 6-, 12-, 24-, 48-, and 96-well plates.
- Calculates the required number of cells and cell suspension volume.
- Accounts for the number of plates, wells per plate, target cells per well, and extra volume.
- Supports volume input in µL and mL.
- Supports scientific notation (e.g. `1e6`).
- Includes input validation and helpful error messages.
- Warns when the calculated cell suspension volume is below 1 µL.

### 2. Interactive Plate Map
- Displays a visual layout of the selected plate format.
- Supports multiple plates.
- Allows users to assign sample names, treatments, and colors to individual wells.
- Allows users to clear individual wells or entire plates.
- Automatically saves the plate layout in the browser using local storage.
- Synchronizes the plate format and number of plates with the calculator.

### 3. Experiment Note
Record important experiment information:
- Experiment title
- Experiment date
- Cell line
- Passage number
- Additional experiment notes

Experiment notes are automatically saved in the browser and included in the experiment summary and exported files.

### 4. Experiment Summary and Export
- Generates an experiment summary containing calculation results and experiment information.
- Allows users to copy the summary.
- Exports experiment data to CSV.
- Exports experiment data to Excel.

## Project Structure

```text
Cell-Seeding-Calculator/
│
├── app.py
├── calculations.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── tests/
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Cell-Seeding-Calculator
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Flask application:

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5001
```

## Running Tests

Run the unit tests with:

```bash
python -m unittest discover -s tests -v
```

## Technologies

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Browser Local Storage
- CSV and Excel export

## Data Storage

Experiment notes and Plate Map assignments are saved locally in the browser using `localStorage`.

This means the saved browser data is not automatically synchronized between different browsers or computers.


