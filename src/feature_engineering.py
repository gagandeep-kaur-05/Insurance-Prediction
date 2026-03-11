# 1. Load training and testing data
# 2. Scale the training data
# 3. Save scaled data in processed folder

from data_preprocessing import load_and_split_data
from sklearn.preprocessing import StandardScaler
import pandas as pd
import pickle

X_train, X_test, y_train, y_test = load_and_split_data()

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.fit_transform(X_test)

# 3. save scaled data into processed folder
pd.DataFrame(X_train_scaled).to_csv("../data/processed/X_train.csv",index=False)
pd.DataFrame(X_test_scaled).to_csv("../data/processed/X_test.csv",index=False)
pd.DataFrame(y_train).to_csv("../data/processed/y_train.csv",index=False)
pd.DataFrame(y_test).to_csv("../data/processed/y_test.csv",index=False)

with open("../artifacts/scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

print('Successfully saved scaled data and scaler object')