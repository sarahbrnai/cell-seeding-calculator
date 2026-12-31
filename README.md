# Cell Seeding Calculator

A Flask-based laboratory planning tool designed to simplify cell culture experiment preparation and organization.

The application combines a cell seeding calculator, experiment dashboard, plate layout planner, experiment notes, and lab calendar in one workspace.

## Features

### 1. Cell Seeding Calculator
Calculate the volumes needed to prepare a cell seeding mixture.

- Supports standard 6-, 12-, 24-, 48-, and 96-well plates.
- Supports custom plate dimensions.
- Calculates the total number of cells required.
- Calculates cell suspension and culture medium volumes.
- Supports final volumes in µL and mL.
- Accepts scientific notation for stock cell concentrations.
- Optional extra volume to account for pipetting losses.
- Warns when the calculated cell suspension volume is below 1 µL.
- Displays a detailed calculation summary.
- Export calculation results to CSV and Excel, where available.

### 2. Experiment Dashboard
A central overview of laboratory activity.

- Total and active experiment statistics.
- Number of plates used.
- Recent experiment records.
- Recent activity timeline.
- Quick Actions for navigating between application sections.

### 3. Plate Map
Plan and organize experimental plate layouts.

- Supports multiple plate formats.
- Assign samples, treatments, and controls to individual wells.
- Customize well colors and labels.
- Automatically assign replicates to consecutive empty wells.
- Navigate between plates.
- Automatically save plate layouts in the browser.

### 4. Experiment Notes
Record and organize experimental details.

- Experiment title and date.
- Cell line information.
- Passage number.
- Free-text experimental notes.
- Automatic saving in the browser.

### 5. Lab Calendar
Schedule and track laboratory activities.

- Monthly calendar view.
- Navigate between months and return to today.
- Add tasks with dates and times.
- Categorize laboratory activities, such as media changes, cell passages, cell seeding, treatments, and sample collection.
- Add cell line, experiment, and additional notes.
- Edit and delete scheduled tasks.
- Mark completed tasks with a checkbox.
- View upcoming and daily tasks.
- Automatically save calendar tasks in the browser.

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- Local Storage for browser-based data persistence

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

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Flask application:

```bash
python app.py
```

Open the local address displayed in the terminal (typically):

```text
http://127.0.0.1:5000
```

## Run Tests

Run the automated tests with:

```bash
python -m unittest discover -s tests -v
```

## Data Storage

The application currently uses browser Local Storage for features such as:

- Plate Map
- Experiment Notes
- Lab Calendar

This means that saved information remains in the same browser on the same device after refreshing the page, but is not automatically synchronized to a server or shared across devices.

## Important Note

This application is intended as a laboratory planning and organization tool.
Always verify calculated volumes and experimental parameters before performing laboratory procedures.