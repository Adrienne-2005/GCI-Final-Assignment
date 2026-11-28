from joblib import load
from src.models import models
from src.plot_result import plots
from utils.utils import load_merged_data
from src.save_model import save_artifacts

df = load_merged_data()
plots(df)

xgb_model = models(df)
save_artifacts(xgb_model)
load('result/data/churn_xgb_pipeline.joblib')





