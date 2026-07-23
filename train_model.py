import pandas as pd

# Load the dataset
data = pd.read_csv("dataset/crop_recommendation.csv")

# Input features
X = data.drop("label", axis=1)

# Output (crop name)
y = data["label"]

print(X.head())
print(y.head())

# spliting the data into training and testing 
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)

#training the model using random forest algorithm
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier()

model.fit(X_train, y_train)

print("Model training completed")

#checking model accuracy
accuracy = model.score(X_test, y_test)

print("Model Accuracy:", accuracy)

#saving the ML alg
import pickle

# save the trained model
pickle.dump(model, open("crop_model.pkl", "wb"))

print("Model saved successfully")