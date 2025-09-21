Vehicle Price Prediction Web App
This project is a machine learning application designed to predict the price of used vehicles based on their various attributes. It includes a Python script for training multiple regression models, evaluating their performance, and saving the best model. The trained model is then served through a user-friendly web interface built with Flask and styled with Tailwind CSS.

Features
Model Training & Evaluation: Trains three different regression models (Linear Regression, Random Forest, and Gradient Boosting) to find the best fit for the data.

Best Model Selection: Automatically evaluates the models based on their R² score and saves the best-performing model for deployment.

Data Preprocessing: Utilizes a scikit-learn pipeline to handle both numerical (scaling) and categorical (one-hot encoding) features.

Web Interface: A clean and responsive UI built with Flask and Tailwind CSS allows users to input vehicle details and receive an instant price prediction.
