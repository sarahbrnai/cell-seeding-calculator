# Cell Seeding Calculator

A Flask-based web application designed to simplify cell seeding calculations and organize cell culture experiments.
The application helps researchers calculate cell suspension volumes, plan plate layouts, document experiments, and keep track of previous experiments - all in one workspace.
This project was developed to make routine cell culture calculations and experiment organization easier, faster, and more consistent.
It combines practical laboratory calculations with simple experiment documentation and visual plate management in a single application.

## Features

### 1. Cell Seeding Calculator
- Supports standard plate formats: 6, 12, 24, 48, and 96 wells.
- Supports custom plate dimensions.
- Calculates the required number of cells and suspension volumes.
- Supports multiple plates and customizable wells per plate.
- Allows users to specify target cell number, stock concentration, final volume, and extra volume percentage.
- Displays the calculated suspension and medium volumes.
- Warns when the required suspension volume is below 1 µL.

### 2. Experiment Dashboard
- Displays the total number of experiments.
- Tracks active experiments and plates used.
- Shows recently completed experiments.
- Provides an activity timeline.
- Allows experiment status updates.
- Stores experiment history locally in the browser.

### 3. Plate Map
- Interactive visual representation of multi-well plates.
- Supports standard and custom plate formats.
- Supports multiple plates within one experiment.
- Allows users to select individual wells and assign descriptions and colors.
- Includes a plate summary.
- Automatically saves plate layouts in browser storage.

### 4. Replicate Planner
- Assigns replicate groups to wells.
- Allows users to select the number of replicates.
- Supports custom colors for replicate groups.
- Provides a visual preview before assigning replicates.

### 5. Experiment Note
- Record experiment title and date.
- Document cell line and passage number.
- Add experiment-specific notes.
- Automatically saves notes in browser storage.

### 6. Export Results
- Export calculation results as CSV.
- Export calculation results as Excel (XLSX).
- Copy an experiment summary to the clipboard.

### 7. Workspace Navigation
The application is organized into three tabs:
- **Calculator** – perform cell seeding calculations.
- **Experiment Note** – document experimental details.
- **Plate Map** – organize wells and replicates visually.

This layout allows users to switch between tools without scrolling through the entire page.

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- Local Storage
- CSV / Excel export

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
    └── test_calculations.py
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

On macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Flask development server:

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

If port 5000 is already in use, check the port configured in `app.py` and use the corresponding address.

## Run Tests

To run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Data Storage

Experiment notes, plate maps, and experiment history are saved locally in the browser using Local Storage.

This means that the information is stored in the browser on the current device and is not automatically synchronized between different computers or browsers.

