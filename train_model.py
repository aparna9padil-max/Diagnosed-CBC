import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle

df = pd.read_excel("cbc_dataset.xlsx")

# Remove extra columns
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

print(df.columns)

X = df.drop("Diagnosis", axis=1)

y = df["Diagnosis"]

label = LabelEncoder()
y = label.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier()

model.fit(X_train, y_train)

print(model.n_features_in_)

pickle.dump(model, open("cbc_model.pkl", "wb"))
pickle.dump(label, open("label_encoder.pkl", "wb"))

print("Model Saved Successfully")