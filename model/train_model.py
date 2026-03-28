"""
train_model.py
Run this ONCE to create the trained model file (model.pkl)
"""

import numpy as np
import pickle
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

np.random.seed(42)
n = 500

distance    = np.random.uniform(0.5, 20, n)     
prep_time   = np.random.uniform(5, 40, n)       
traffic     = np.random.choice([1, 2, 3], n)     


delivery_time = (
    distance * 3          
    + prep_time          
    + traffic * 5        
    + np.random.normal(0, 3, n)  
)
delivery_time = np.clip(delivery_time, 5, None)  

X = np.column_stack([distance, prep_time, traffic])
y = delivery_time

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LinearRegression()
model.fit(X_train, y_train)

score = model.score(X_test, y_test)
print(f"✅ Model trained!  R² = {score:.4f}")


with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ model.pkl saved in model/ folder")
