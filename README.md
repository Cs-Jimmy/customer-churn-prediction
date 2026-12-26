# Customer Churn Prediction

This project looks at why telecom customers leave and predicts whether a given customer is likely to churn. It uses data on 7,043 customers and includes:

- A Flask web app to train the model and get a churn prediction with its probability.
- An interactive Dash dashboard comparing churned and retained customers.
- A notebook with the analysis and modelling, plus SQL queries for business insights.

## Web App

![Web app](screenshots/screenshot_1.png)

![Web app](screenshots/screenshot_2.png)

## Repository Structure

```
.
├── screenshots/
├── static/
│   └── script.js
├── templates/
│   └── index.html
├── app.py               
├── dashboard.py          
├── Churn_project.ipynb      
├── Predict_module.ipynb     
├── WindowFunctions.sql       
├── churn_full_pipeline.pkl   
├── Dataset2.csv             
├── Dataset2_cleaned.csv     
├── requirements.txt
└── README.md
```

## How to Run

Requires Python 3.11.

```bash
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt

python app.py                  # web app: http://127.0.0.1:5000
python dashboard.py            # dashboard (second terminal, venv activated): http://localhost:8050
```

## Contributors

Laila Shawky, Basmala El-Batran, Malak Salem, Jumanah Rushdi.

*Data Visualization course project (SLB442).*
