
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output

df = pd.read_csv("Dataset2_cleaned.csv")

print("=" * 60)
print("Dashboard Data Loaded Successfully!")
print("=" * 60)
print(f"Total Rows: {df.shape[0]}")
print(f"Total Columns: {df.shape[1]}")
print(f"\nChurn Distribution:\n{df['Churn'].value_counts()}")
print("=" * 60)

app = Dash(__name__)
app.title = "Churn Analysis Dashboard"

app.layout = html.Div([
    
    html.Div([
        html.H1(
            "Customer Churn Analysis Dashboard",
            style={
                'textAlign': 'center',
                'color': '#2c3e50',
                'marginBottom': '10px',
                'fontFamily': 'Arial, sans-serif',
                'fontWeight': 'bold'
            }
        ),
        html.P(
            "Analyze customer churn patterns across services, payment methods, and demographics",
            style={
                'textAlign': 'center',
                'fontSize': '18px',
                'color': '#7f8c8d',
                'marginBottom': '30px',
                'fontFamily': 'Arial, sans-serif'
            }
        ),
    ]),
    
    html.Hr(style={'marginBottom': '30px', 'border': '2px solid #3498db'}),
    
    # Metrics
    html.Div(id='metrics-row', style={'marginBottom': '30px'}),
    
    html.Div([
        html.Label(
            "Customer Segment:",
            style={
                'fontSize': '18px',
                'fontWeight': 'bold',
                'color': '#34495e',
                'marginBottom': '15px',
                'display': 'block',
                'fontFamily': 'Arial, sans-serif',
                'textAlign': 'center'
            }
        ),
        dcc.RadioItems(
            id='churn-radio',
            options=[
                {'label': ' Churned Customers', 'value': 'Yes'},
                {'label': ' Not Churned Customers', 'value': 'No'}
            ],
            value='Yes',
            inline=True,
            style={
                'fontSize': '16px',
                'fontFamily': 'Arial, sans-serif',
                'textAlign': 'center'
            },
            labelStyle={
                'marginRight': '40px',
                'cursor': 'pointer'
            }
        )
    ], style={
        'padding': '25px',
        'backgroundColor': '#ecf0f1',
        'borderRadius': '10px',
        'marginBottom': '40px',
        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
        'textAlign': 'center'
    }),
    
    # Chart 1: Services Adoption - Horizontal Bar
    html.Div([
        html.H3(
            "Services Adoption Overview",
            style={
                'textAlign': 'center',
                'color': '#34495e',
                'marginBottom': '20px',
                'fontFamily': 'Arial, sans-serif'
            }
        ),
        dcc.Graph(id='chart-services', config={'displayModeBar': False})
    ], style={
        'marginBottom': '40px',
        'padding': '20px',
        'backgroundColor': '#ffffff',
        'borderRadius': '10px',
        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)'
    }),
    
    html.Div([
        # Chart 2: Payment Method - Donut
        html.Div([
            html.H3(
                "Payment Method Distribution",
                style={
                    'textAlign': 'center',
                    'color': '#34495e',
                    'marginBottom': '20px',
                    'fontFamily': 'Arial, sans-serif'
                }
            ),
            dcc.Graph(id='chart-payment', config={'displayModeBar': False})
        ], style={
            'width': '48%',
            'display': 'inline-block',
            'padding': '20px',
            'backgroundColor': '#ffffff',
            'borderRadius': '10px',
            'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
            'marginRight': '2%',
            'verticalAlign': 'top'
        }),
        
        # Chart 3: Contract Type - Donut
        html.Div([
            html.H3(
                "Contract Type Distribution",
                style={
                    'textAlign': 'center',
                    'color': '#34495e',
                    'marginBottom': '20px',
                    'fontFamily': 'Arial, sans-serif'
                }
            ),
            dcc.Graph(id='chart-contract', config={'displayModeBar': False})
        ], style={
            'width': '48%',
            'display': 'inline-block',
            'padding': '20px',
            'backgroundColor': '#ffffff',
            'borderRadius': '10px',
            'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
            'verticalAlign': 'top'
        })
    ], style={'marginBottom': '40px'}),
    
    # Chart 4: Demographics - Grouped Bar
    html.Div([
        html.H3(
            "Demographics Overview",
            style={
                'textAlign': 'center',
                'color': '#34495e',
                'marginBottom': '20px',
                'fontFamily': 'Arial, sans-serif'
            }
        ),
        dcc.Graph(id='chart-demographics', config={'displayModeBar': False})
    ], style={
        'marginBottom': '30px',
        'padding': '20px',
        'backgroundColor': '#ffffff',
        'borderRadius': '10px',
        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)'
    }),
    
    html.Div([
        html.P(
            "Data Visualization Project 2025",
            style={
                'textAlign': 'center',
                'color': '#95a5a6',
                'fontSize': '14px',
                'marginTop': '30px',
                'fontFamily': 'Arial, sans-serif'
            }
        )
    ])
    
], style={
    'padding': '30px',
    'backgroundColor': '#f5f6fa',
    'fontFamily': 'Arial, sans-serif',
    'minHeight': '100vh'
})

@app.callback(
    [Output('metrics-row', 'children'),
     Output('chart-services', 'figure'),
     Output('chart-payment', 'figure'),
     Output('chart-contract', 'figure'),
     Output('chart-demographics', 'figure')],
    [Input('churn-radio', 'value')]
)
def update_dashboard(selected_churn):
    
    filtered_df = df[df['Churn'] == selected_churn].copy()
    segment_label = "Churned Customers" if selected_churn == 'Yes' else "Not Churned Customers"
    
    # Metrics
    total_customers = len(filtered_df)
    total_all = len(df)
    segment_percentage = (total_customers / total_all * 100) if total_all > 0 else 0
    avg_monthly_charges = filtered_df['MonthlyCharges'].mean()
    
    metrics = html.Div([
        html.Div([
            html.Div([
                html.H2(
                    f"{total_customers:,}",
                    style={
                        'color': '#2c3e50',
                        'margin': '0',
                        'fontSize': '36px',
                        'fontWeight': 'bold',
                        'fontFamily': 'Arial, sans-serif'
                    }
                ),
                html.P(
                    "Total Customers",
                    style={
                        'color': '#7f8c8d',
                        'fontSize': '14px',
                        'marginTop': '5px',
                        'marginBottom': '0',
                        'fontFamily': 'Arial, sans-serif'
                    }
                )
            ], style={'textAlign': 'center'})
        ], style={
            'width': '31%',
            'display': 'inline-block',
            'padding': '25px 15px',
            'backgroundColor': '#ffffff',
            'borderRadius': '10px',
            'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
            'marginRight': '3%',
            'border': '3px solid #3498db'
        }),
        
        html.Div([
            html.Div([
                html.H2(
                    f"{segment_percentage:.1f}%",
                    style={
                        'color': '#e74c3c' if selected_churn == 'Yes' else '#2ecc71',
                        'margin': '0',
                        'fontSize': '36px',
                        'fontWeight': 'bold',
                        'fontFamily': 'Arial, sans-serif'
                    }
                ),
                html.P(
                    "of Total Base",
                    style={
                        'color': '#7f8c8d',
                        'fontSize': '14px',
                        'marginTop': '5px',
                        'marginBottom': '0',
                        'fontFamily': 'Arial, sans-serif'
                    }
                )
            ], style={'textAlign': 'center'})
        ], style={
            'width': '31%',
            'display': 'inline-block',
            'padding': '25px 15px',
            'backgroundColor': '#ffffff',
            'borderRadius': '10px',
            'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
            'marginRight': '3%',
            'border': '3px solid ' + ('#e74c3c' if selected_churn == 'Yes' else '#2ecc71')
        }),
        
        html.Div([
            html.Div([
                html.H2(
                    f"${avg_monthly_charges:.2f}",
                    style={
                        'color': '#3498db',
                        'margin': '0',
                        'fontSize': '36px',
                        'fontWeight': 'bold',
                        'fontFamily': 'Arial, sans-serif'
                    }
                ),
                html.P(
                    "Avg Monthly Charges",
                    style={
                        'color': '#7f8c8d',
                        'fontSize': '14px',
                        'marginTop': '5px',
                        'marginBottom': '0',
                        'fontFamily': 'Arial, sans-serif'
                    }
                )
            ], style={'textAlign': 'center'})
        ], style={
            'width': '31%',
            'display': 'inline-block',
            'padding': '25px 15px',
            'backgroundColor': '#ffffff',
            'borderRadius': '10px',
            'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
            'border': '3px solid #9b59b6'
        })
    ])
    
    # Chart 1: Services Adoption - Horizontal Bar
    services = [
        ('PhoneService', 'Phone Service'),
        ('InternetService', 'Internet Service'),
        ('OnlineSecurity', 'Online Security'),
        ('OnlineBackup', 'Online Backup'),
        ('TechSupport', 'Tech Support'),
        ('StreamingTV', 'Streaming TV')
    ]
    
    service_data = []
    for service_col, service_name in services:
        if service_col in filtered_df.columns:
            if service_col in ['PhoneService', 'InternetService']:
                yes_count = len(filtered_df[filtered_df[service_col] != 'No'])
            else:
                yes_count = len(filtered_df[filtered_df[service_col] == 'Yes'])
            
            total = len(filtered_df)
            percentage = (yes_count / total * 100) if total > 0 else 0
            
            service_data.append({
                'Service': service_name,
                'Percentage': percentage,
                'Count': yes_count
            })
    
    service_df = pd.DataFrame(service_data)
    service_df = service_df.sort_values('Percentage', ascending=True)
    
    fig_services = go.Figure()
    
    fig_services.add_trace(go.Bar(
        y=service_df['Service'],
        x=service_df['Percentage'],
        orientation='h',
        text=[f"{p:.1f}%" for p in service_df['Percentage']],
        textposition='outside',
        marker=dict(
            color=service_df['Percentage'],
            colorscale='Viridis',
            showscale=False
        ),
        hovertemplate='<b>%{y}</b><br>Adoption: %{x:.1f}%<br>Count: %{customdata}<extra></extra>',
        customdata=service_df['Count']
    ))
    
    fig_services.update_layout(
        title=f'Service Adoption Rates - {segment_label}',
        xaxis_title='Adoption Rate (%)',
        yaxis_title='',
        font=dict(size=12, family='Arial'),
        plot_bgcolor='rgba(0,0,0,0)',
        height=400,
        template='plotly_white',
        xaxis=dict(range=[0, max(service_df['Percentage']) * 1.15])
    )
    
    # Chart 2: Payment Method - Donut
    payment_counts = filtered_df['PaymentMethod'].value_counts().reset_index()
    payment_counts.columns = ['PaymentMethod', 'Count']
    
    fig_payment = px.pie(
        payment_counts,
        values='Count',
        names='PaymentMethod',
        title=f'Payment Method - {segment_label}',
        template='plotly_white',
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    
    fig_payment.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>'
    )
    
    fig_payment.update_layout(
        font=dict(size=11, family='Arial'),
        height=500,
        showlegend=True,
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.05,
            font=dict(size=10)
        )
    )
    
    # Chart 3: Contract Type - Donut
    contract_counts = filtered_df['Contract'].value_counts().reset_index()
    contract_counts.columns = ['Contract', 'Count']
    
    fig_contract = px.pie(
        contract_counts,
        values='Count',
        names='Contract',
        title=f'Contract Type - {segment_label}',
        template='plotly_white',
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Pastel1
    )
    
    fig_contract.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>'
    )
    
    fig_contract.update_layout(
        font=dict(size=11, family='Arial'),
        height=500,
        showlegend=True,
        legend=dict(
            orientation="v",
            yanchor="middle",
            y=0.5,
            xanchor="left",
            x=1.05,
            font=dict(size=10)
        )
    )
    
    # Chart 4: Demographics - Grouped Bar
    demographics = [
        ('gender', 'Gender'),
        ('SeniorCitizen', 'Senior Citizen'),
        ('Partner', 'Has Partner'),
        ('Dependents', 'Has Dependents')
    ]
    
    demo_data = []
    for demo_col, demo_name in demographics:
        if demo_col in filtered_df.columns:
            value_counts = filtered_df[demo_col].value_counts()
            for value, count in value_counts.items():
                percentage = (count / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
                demo_data.append({
                    'Category': demo_name,
                    'Value': str(value),
                    'Percentage': percentage,
                    'Count': count
                })
    
    demo_df = pd.DataFrame(demo_data)
    
    fig_demographics = px.bar(
        demo_df,
        x='Category',
        y='Percentage',
        color='Value',
        barmode='group',
        title=f'Demographics - {segment_label}',
        labels={'Percentage': 'Percentage (%)'},
        template='plotly_white',
        color_discrete_sequence=px.colors.qualitative.Pastel,
        text='Percentage'
    )
    
    fig_demographics.update_traces(
        texttemplate='%{text:.1f}%',
        textposition='outside',
        hovertemplate='<b>%{x}</b><br>%{fullData.name}<br>Percentage: %{y:.1f}%<br>Count: %{customdata}<extra></extra>',
        customdata=demo_df['Count']
    )
    
    fig_demographics.update_layout(
        xaxis_title='Demographic Category',
        yaxis_title='Percentage (%)',
        legend_title='Value',
        font=dict(size=12, family='Arial'),
        plot_bgcolor='rgba(0,0,0,0)',
        height=450,
        yaxis=dict(range=[0, 100]),
        legend=dict(font=dict(size=11))
    )
    
    return metrics, fig_services, fig_payment, fig_contract, fig_demographics

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("Starting Dashboard...")
    print("=" * 60)
    print("Open: http://localhost:8050")
    print("=" * 60 + "\n")
    
    app.run(debug=True, port=8050)