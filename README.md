# India Inflation Atlas - GoI Stats Hackathon

A comprehensive web dashboard for analyzing Consumer Price Index (CPI) data across India, built with Python, Dash, and SQLite database.

## Features

- **Interactive Data Visualization**: Explore price trends through various chart types (line, bar, heatmap, seasonal decomposition)
- **State-wise Analysis**: Analyze inflation patterns across different Indian states and regions (rural, urban, combined)
- **Comparative Analysis**: Compare price indices between different items or states
- **Forecasting**: Use machine learning models (Linear Regression, Moving Average, Exponential Smoothing) to forecast future price trends
- **Choropleth Map**: Interactive map showing current inflation levels across India
- **SQLite Database**: Efficient data storage and querying using SQL
- **Responsive Design**: Modern, mobile-friendly UI built with Dash Bootstrap Components

## Technologies Used

- **Backend**: Python, SQLite
- **Frontend**: Dash, Plotly, Bootstrap
- **Machine Learning**: Scikit-learn
- **Data Processing**: Pandas, NumPy
- **Deployment**: Heroku (recommended)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Gouthamchoudary/India-Inflation-Atlas-GOI-Stats-Hackathon-.git
cd India-Inflation-Atlas-GOI-Stats-Hackathon-
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up the database:
```bash
python setup_db.py
```

4. Run the application:
```bash
python model.py
```

The dashboard will be available at `http://127.0.0.1:8050/`

## Deployment to Heroku

1. Create a Heroku account and install Heroku CLI
2. Login to Heroku:
```bash
heroku login
```

3. Create a new Heroku app:
```bash
heroku create your-app-name
```

4. Add buildpacks for Python:
```bash
heroku buildpacks:add heroku/python
```

5. Push to Heroku:
```bash
git push heroku main
```

6. Open the app:
```bash
heroku open
```

## Database Features

The application uses SQLite database with the following features:

- **Data Storage**: All CPI data stored in relational database tables
- **SQL Queries**: Custom SQL queries for advanced analytics
- **Performance**: Indexed tables for fast data retrieval
- **Export Functionality**: Download filtered data as CSV files

### Database Schema

#### item_index table
```sql
CREATE TABLE item_index (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT,
    year INTEGER,
    month INTEGER,
    combined_index REAL,
    date TEXT
);
```

#### state_index table
```sql
CREATE TABLE state_index (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state TEXT,
    year INTEGER,
    month INTEGER,
    combined REAL,
    rural REAL,
    urban REAL,
    date TEXT
);
```

### SQL Query Examples

The application includes custom SQL functions for insights:

- Get top 5 most volatile items by price range
- Calculate average inflation by state
- Filter data by date ranges efficiently

## Screenshots

### Dashboard Overview
![Dashboard Overview](https://github.com/user-attachments/assets/775c12a7-1249-47c4-991d-aa63bf2f715e)

### Item Comparison
![Item Comparison](https://github.com/user-attachments/assets/8028c766-9a29-4c3c-ab9a-754852776e18)

### Seasonal Analysis
![Seasonal Analysis](https://github.com/user-attachments/assets/cb4e078d-491b-4f2e-9095-2bb2a5dc709b)

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is part of the GoI Stats Hackathon submission.
