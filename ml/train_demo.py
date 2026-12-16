"""Synthetic dataset ML pipeline demo only; not valid for real educational decisions."""
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from joblib import dump

data = Path(__file__).resolve().parents[1] / "data/student_samples.csv"
df = pd.read_csv(data)
features = ["education_level","stream","marks","interest","budget","state"]
cat = ["education_level","stream","interest","state"]
prep = ColumnTransformer([("cat",OneHotEncoder(handle_unknown="ignore"),cat),("num","passthrough",["marks","budget"])])
pipe = Pipeline([("prep",prep),("model",RandomForestClassifier(n_estimators=40,random_state=42))])
X_train,X_test,y_train,y_test = train_test_split(df[features],df.label,test_size=.3,random_state=42)
pipe.fit(X_train,y_train)
print(classification_report(y_test,pipe.predict(X_test),zero_division=0))
dump(pipe,Path(__file__).with_name("model.joblib"))
print("Saved demo model. Tiny synthetic data: metrics are not meaningful.")
