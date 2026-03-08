from flask import Flask, render_template, request
from database import get_summary_stats
import graphs

app = Flask(__name__)

@app.route('/')
def home():
    stats = get_summary_stats()
    return render_template('index.html', stats=stats)

@app.route('/charging')
def charging():
    plot_json = graphs.get_charging_graphs()
    return render_template('charging.html', graphs=plot_json)

@app.route('/battery')
def battery():
    plot_json = graphs.get_battery_graphs()
    return render_template('battery.html', graphs=plot_json)

@app.route('/models')
def models():
    plot_json = graphs.get_model_comparison_graphs()
    return render_template('models.html', graphs=plot_json)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
