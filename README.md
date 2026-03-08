# Electric Vehicle Analytics Dashboard

This project is a complete data analytics system that analyzes Electric Vehicle (EV) data such as charging patterns, battery performance, and EV model efficiency using **real-world CSV datasets**.

The insights are visualized using natively embedded interactive **Plotly charts** within a **Flask** web application. Because there are no external dependencies on services like Tableau Public, this repository is completely self-contained and ready to be deployed to any Python hosting provider via GitHub.

## Project Structure

- `data/`: Contains the four real-world CSV files (`EVIndia.csv`, `ElectricCarData_Clean.csv`, `electric_vehicle_charging_station_list.csv`, `Cheapestelectriccars-EVDatabase.csv`).
- `templates/`: Flask HTML templates for the web app UI (built with Bootstrap and Plotly.js).
- `static/`: Contains Custom CSS and JS.
- `app.py`: The main Flask web server defining all the routes.
- `database.py`: Handles SQLite database connections and statistics queries.
- `graphs.py`: Uses Pandas and Plotly Express to generate JSON chart configurations.
- `data_loader.py`: A Python script to ingest the separate CSV files into an SQLite database `ev_database.db`.
- `requirements.txt`: Python package dependencies including Flask, Pandas, and Plotly.

## Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-url>
cd ev-analytics-dashboard
```

### 2. Set up the Environment

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **macOS/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Load the Datasets

Run the provided script to parse the `data/` folder CSVs, clean them, and automatically create the SQLite database `ev_database.db`:

```bash
python data_loader.py
```

### 5. Run the Application

Start the Flask application server:

```bash
python app.py
```

Open a web browser and navigate to `http://127.0.0.1:5001/`.

## Scenarios Analyzed

1. **Charging Infrastructure Analytics**: Visualizing top regions/cities by number of stations, geographic charging density (heatmap), and the distribution of charging power ratings.
2. **Battery Performance & Efficiency**: Analyzing global EV models to understand the correlation between battery efficiency (Wh/km) vs total range, and efficiency vs price.
3. **EV Model Comparison**: Comparing the top budget-friendly electric vehicles listed against each other on metrics such as Price, Range, and Energy Efficiency.
