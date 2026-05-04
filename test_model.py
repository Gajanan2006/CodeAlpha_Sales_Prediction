import pickle
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

model_path = r'c:\Users\Lenovo\OneDrive\Desktop\CodeAlpha_Sales_Prediction\model\sales_model.pkl'

try:
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    print("Model type:", type(model))
    
    # Try prediction
    sample_data = pd.DataFrame({'TV': [230.1], 'Radio': [37.8], 'Newspaper': [69.2]})
    pred = model.predict(sample_data)
    print("Prediction with TV, Radio, Newspaper:", pred)
except Exception as e:
    print("Error:", e)
