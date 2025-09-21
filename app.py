from flask import Flask, request, render_template # type: ignore
import pandas as pd # type: ignore
import pickle

app = Flask(__name__)

# Load the trained model pipeline
try:
    with open('trained_model.pkl', 'rb') as file:
        model = pickle.load(file)
    print("Model loaded successfully!")
except FileNotFoundError:
    print("Error: trained_model.pkl not found. Please run the training script first.")
    model = None
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

@app.route('/')
def home():
    # Renders the main page with the input form.
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return render_template('index.html', prediction_text='Error: Model is not loaded.')

    try:
        # Get all the input values from the form
        form_values = {
            'make': [request.form['make']],
            'model': [request.form['model']],
            'year': [int(request.form['year'])],
            'mileage': [int(request.form['mileage'])],
            'engine_hp': [int(request.form['engine_hp'])],
            'transmission': [request.form['transmission']],
            'fuel_type': [request.form['fuel_type']],
            'body_type': [request.form['body_type']],
            'owner_count': [int(request.form['owner_count'])],
            'accident_history': [request.form['accident_history']],
            'condition': [request.form['condition']],
            'vehicle_age': [int(request.form['vehicle_age'])],
            'mileage_per_year': [float(request.form['mileage_per_year'])]
        }
        
        # Create a pandas DataFrame with the correct column order
        input_df = pd.DataFrame(form_values)
        
        print("Input DataFrame for prediction:\n", input_df)

        # Make a prediction
        prediction = model.predict(input_df)
        
        output = round(prediction[0], 2)
        
        # Render the page again with the prediction result
        return render_template('index.html', prediction_text=f'Predicted Vehicle Price: ${output}')

    except Exception as e:
        print(f"Error during prediction: {e}")
        return render_template('index.html', prediction_text=f'An error occurred: {e}')

if __name__ == "__main__":
    app.run(debug=True)
