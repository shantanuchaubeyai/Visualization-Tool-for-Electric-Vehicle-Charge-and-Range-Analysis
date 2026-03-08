import json
import plotly
import plotly.express as px
import pandas as pd
from database import get_table_data

def get_charging_graphs():
    stations = get_table_data('charging_stations')
    
    graphs = {}
    
    if not stations.empty:
        # Avoid na regions
        v_stations = stations.dropna(subset=['region'])
        
        # 1. Charging stations by city/region
        region_counts = v_stations['region'].value_counts().reset_index()
        region_counts.columns = ['region', 'count']
        fig1 = px.bar(region_counts.head(15), x='region', y='count', 
                     title="Top 15 Regions by Charging Stations",
                     labels={'region': 'Region/City', 'count': 'Number of Stations'})
        graphs['stations_by_city'] = json.dumps(fig1, cls=plotly.utils.PlotlyJSONEncoder)
        
        # 2. Charging heatmap (pseudo-demand by locations)
        fig2 = px.density_mapbox(v_stations, lat='latitude', lon='longitude', zoom=3,
                                 mapbox_style="carto-positron",
                                 title="Charging Station Heatmap")
        graphs['charging_heatmap'] = json.dumps(fig2, cls=plotly.utils.PlotlyJSONEncoder)

        # 3. Charging power distribution
        fig3 = px.histogram(stations, x='power',
                            title="Charging Power Distribution",
                            labels={'power': 'Power Rating'})
        # Limit to top 10 frequencies to avoid messy x-axis if there are many unique strings
        power_counts = stations['power'].value_counts().nlargest(10).index
        fig3.update_xaxes(categoryorder='array', categoryarray=power_counts)
        graphs['power_distribution'] = json.dumps(fig3, cls=plotly.utils.PlotlyJSONEncoder)

    return graphs

def get_battery_graphs():
    ev_models = get_table_data('ev_models')
    graphs = {}
    
    if not ev_models.empty:
        # The columns are: Brand,Model,...,Range_Km,Efficiency_WhKm,... PriceEuro
        
        # Convert necessary columns to numeric
        ev_models['Range_Km'] = pd.to_numeric(ev_models['Range_Km'], errors='coerce')
        ev_models['Efficiency_WhKm'] = pd.to_numeric(ev_models['Efficiency_WhKm'], errors='coerce')
        ev_models['PriceEuro'] = pd.to_numeric(ev_models['PriceEuro'], errors='coerce')
        
        ev_models = ev_models.dropna(subset=['Range_Km', 'Efficiency_WhKm', 'PriceEuro'])
        ev_models['Full_Name'] = ev_models['Brand'] + " " + ev_models['Model']

        # battery capacity isn't explicitly there but can be roughly derived or we just plot range vs cost/efficiency
        # We will plot Efficiency vs Range
        fig1 = px.scatter(ev_models, x='Efficiency_WhKm', y='Range_Km', color='Brand',
                          hover_name='Full_Name',
                          title="Efficiency vs Range",
                          labels={'Efficiency_WhKm': 'Efficiency (Wh/Km)', 'Range_Km': 'Range (Km)'})
        graphs['efficiency_vs_range'] = json.dumps(fig1, cls=plotly.utils.PlotlyJSONEncoder)

        # Efficiency vs Cost
        fig2 = px.scatter(ev_models, x='Efficiency_WhKm', y='PriceEuro', color='Brand',
                          hover_name='Full_Name',
                          title="Efficiency vs Price (€)",
                          labels={'Efficiency_WhKm': 'Efficiency (Wh/Km)', 'PriceEuro': 'Price (€)'})
        graphs['efficiency_vs_cost'] = json.dumps(fig2, cls=plotly.utils.PlotlyJSONEncoder)
        
    return graphs

def get_model_comparison_graphs():
    # Use cheap_cars dataset or ev_models. Let's use cheap_cars for this one to mix it up
    cheap = get_table_data('cheap_cars')
    graphs = {}
    
    if not cheap.empty:
        # Columns: Name,Subtitle,Acceleration,TopSpeed,Range,Efficiency,...
        # Clean numeric data
        cheap['Range_Num'] = cheap['Range'].str.replace(' km', '').astype(float)
        cheap['Efficiency_Num'] = cheap['Efficiency'].str.replace(' Wh/km', '').astype(float)
        
        # Clean German Price
        cheap['Price_Num'] = cheap['PriceinGermany'].str.replace('€', '').str.replace(',', '').str.replace('N/A', '0')
        cheap['Price_Num'] = pd.to_numeric(cheap['Price_Num'], errors='coerce')
        
        # Filter valid data
        valid_cheap = cheap[cheap['Price_Num'] > 0].sort_values('Price_Num').head(20) # Top 20 cheapest that have a price
        
        fig1 = px.bar(valid_cheap, x='Name', y='Price_Num', color='Name',
                      title="Price Comparison (Top 20 Cheapest SUVs/Cars in Germany)",
                      labels={'Price_Num': 'Price (€)', 'Name': 'EV Model'})
        graphs['price_comp'] = json.dumps(fig1, cls=plotly.utils.PlotlyJSONEncoder)
        
        fig2 = px.bar(valid_cheap, x='Name', y='Range_Num', color='Name',
                      title="Range Comparison",
                      labels={'Range_Num': 'Range (km)', 'Name': 'EV Model'})
        graphs['range_comp'] = json.dumps(fig2, cls=plotly.utils.PlotlyJSONEncoder)
        
        fig3 = px.bar(valid_cheap, x='Name', y='Efficiency_Num', color='Name',
                      title="Efficiency Comparison",
                      labels={'Efficiency_Num': 'Efficiency (Wh/km)', 'Name': 'EV Model'})
        graphs['eff_comp'] = json.dumps(fig3, cls=plotly.utils.PlotlyJSONEncoder)

    return graphs
