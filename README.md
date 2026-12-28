# Cell Seeding Calculator

A web-based application for planning cell seeding experiments. The Cell Seeding Calculator helps researchers calculate the required cell suspension and culture medium volumes based on plate format, number of wells, target cell count, and stock cell concentration.

The application also includes an interactive Plate Map for organizing experimental conditions and recording sample assignments.

## Features

### 1. Cell Seeding Calculator
- Supports 6-, 12-, 24-, 48-, and 96-well plates.
- Calculates the total number of wells based on the number of plates and wells per plate.
- Calculates the required number of cells per experiment.
- Calculates the cell suspension volume and culture medium volume.
- Supports final volume input in µL or mL.
- Includes an optional extra-volume percentage to compensate for pipetting losses.
- Supports scientific notation for cell concentrations (e.g., `1e6` cells/mL).
- Validates user inputs and displays helpful error messages.
- Displays a warning when the calculated cell suspension volume is below 1 µL.

### 2. Experiment Summary
After performing a calculation, the application generates an experiment summary containing the input parameters and calculated results.

- Displays plate format, number of plates, and total wells.
- Summarizes cell requirements and preparation volumes.
- Includes the final cell concentration.
- Provides a **Copy Summary** button to copy the experiment details to the clipboard.

### 3. Export Results
Calculation results can be exported for documentation and further analysis.

- **CSV export:** Download the experiment summary as a CSV file.
- **Excel export:** Download a formatted `.xlsx` spreadsheet.
- Exported files include the experiment parameters and calculated results.

### 4. Interactive Plate Map
The Plate Map allows users to organize samples and experimental conditions across multiple plates.

- Supports 6-, 12-, 24-, 48-, and 96-well plate layouts.
- Supports multiple plates.
- Click individual wells to assign sample or treatment names.
- Assign colors to experimental groups, such as controls and treatments.
- Edit or clear individual wells.
- Clear all assignments from the selected plate.
- Automatically synchronizes plate format and plate count with the calculator.
- Automatically saves plate assignments in the browser using `localStorage`.

**Note:** Plate Map assignments are saved locally in the browser and are separate from the exported calculation summary.

## Project Structure

```text
Cell-Seeding-Calculator/
│
├── app.py
├── calculations.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── tests/
│   └── ...
│
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Cell-Seeding-Calculator
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Start the Flask development server:

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5001
```

To stop the server, press `Control + C` in the terminal.

## Technologies Used

- **Python** – Calculation logic and application backend.
- **Flask** – Web application framework.
- **HTML** – Application structure and interface.
- **CSS** – Styling and responsive layout.
- **JavaScript** – Interactive Plate Map, automatic saving, and clipboard functionality.
- **openpyxl** – Excel file generation.

