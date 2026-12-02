from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "src" / "data"
MODEL_PATH = BASE_DIR / "src" / "app" / "credit_model.joblib"
TARGET_COL = "score_credito"
ID_COL = "id_cliente"
DROP_COLS = [TARGET_COL, ID_COL]

def load_data():
  df = pd.read_csv(DATA_DIR / "clientes.csv")
  novos = pd.read_csv(DATA_DIR / "novos_clientes.csv")
  return df, novos

def get_feature_cols(df: pd.DataFrame): return [c for c in df.columns if c not in DROP_COLS]

def build_pipeline(df: pd.DataFrame):
  features = get_feature_cols(df)
  num_cols = df[features].select_dtypes(include=["number"]).columns.tolist()
  cat_cols = [c for c in features if c not in num_cols]
  preprocessor = ColumnTransformer(
    transformers=[
      ("num", Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
      ]), num_cols),
      ("cat", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
      ]), cat_cols)
    ]
  )

  model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
      n_estimators=300, random_state=42,n_jobs=-1, class_weight="balanced"
    ))
  ])
  return model, features

def train_and_evaluate():
  df, _ = load_data()
  features = get_feature_cols(df)
  X = df[features]
  y = df[TARGET_COL]
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
  model, _ = build_pipeline(df)
  model.fit(X_train, y_train)
  y_pred = model.predict(X_test)
  metrics = {
    "accuracy": float(accuracy_score(y_test, y_pred)),
    "report": classification_report(y_test, y_pred, output_dict=True)
  }

  joblib.dump(model, MODEL_PATH)
  return model, metrics

def load_or_train_model():
  if MODEL_PATH.exists(): return joblib.load(MODEL_PATH)
  model, _ = train_and_evaluate()
  return model

def predict_new_clients():
  df, novos = load_data()
  model = load_or_train_model()
  features = get_feature_cols(df)
  X = novos[features]
  pred = model.predict(X)
  proba = model.predict_proba(X)
  classes = list(model.named_steps["classifier"].classes_)
  result = novos.copy()
  result["score_credito_previsto"] = pred
  for i, cls in enumerate(classes): result[f"prob_{cls}"] = proba[:, i]
  result["decisao"] = result["score_credito_previsto"].map({
    "Good": "APROVADO", "Standard": "ANALISE", "Poor": "NEGADO"
  }).fillna("ANALISE")

  return result

def predict_single_client(client: dict):
  model = load_or_train_model()
  df = pd.DataFrame([client])
  pred = str(model.predict(df)[0])
  proba = model.predict_proba(df)[0]
  classes = list(model.named_steps["classifier"].classes_)
  probs = {str(c): float(p) for c, p in zip(classes, proba)}
  decisao = { "Good": "APROVADO", "Standard": "ANALISE", "Poor": "NEGADO" }.get(pred, "ANALISE")

  return { "score_credito": pred, "probabilidades": probs, "decisao": decisao }
  