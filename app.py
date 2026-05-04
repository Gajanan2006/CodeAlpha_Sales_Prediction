from flask import Flask, request, jsonify, render_template, send_from_directory
import pickle
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
import os

app = Flask(__name__)

# Load model
model_path = 'model/sales_model.pkl'
try:
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
except Exception as e:
    print("Error loading model:", e)
    model = None

# Load historical data for graphs
data_path = 'data/Advertising.csv'
try:
    df = pd.read_csv(data_path, index_col=0)
except Exception as e:
    print("Error loading data:", e)
    df = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/images/<path:filename>')
def serve_image(filename):
    return send_from_directory('images', filename)

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500
        
    try:
        data = request.json
        tv = float(data.get('TV', 0))
        radio = float(data.get('Radio', 0))
        newspaper = float(data.get('Newspaper', 0))
        
        # Make prediction
        input_data = pd.DataFrame({'TV': [tv], 'Radio': [radio], 'Newspaper': [newspaper]})
        prediction = model.predict(input_data)[0]
        
        # Generate Plotly charts
        graphs = []
        
        if df is not None:
            # 1. 3D Scatter Plot
            fig1 = px.scatter_3d(df, x='TV', y='Radio', z='Sales', color='Sales',
                                 title='Historical Sales vs TV & Radio',
                                 color_continuous_scale='Viridis')
            # Add predicted point
            fig1.add_trace(go.Scatter3d(x=[tv], y=[radio], z=[prediction], 
                                        mode='markers', 
                                        marker=dict(size=10, color='red', symbol='cross'),
                                        name='Prediction'))
            fig1.update_layout(template='plotly_dark', margin=dict(l=0, r=0, b=0, t=40), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            graphs.append(fig1.to_json())
            
            # 2. Bar Chart of the inputted ad budgets
            fig2 = go.Figure(data=[
                go.Bar(name='Budgets', x=['TV', 'Radio', 'Newspaper'], y=[tv, radio, newspaper], marker_color=['#00f2fe', '#4facfe', '#f093fb'])
            ])
            fig2.update_layout(title='Advertising Budgets Breakdown', template='plotly_dark', margin=dict(l=0, r=0, b=0, t=40), paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            graphs.append(fig2.to_json())

        return jsonify({
            'prediction': round(prediction, 2),
            'graphs': graphs
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
