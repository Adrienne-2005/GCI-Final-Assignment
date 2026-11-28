from src.models import models
from src.validations import validations
from utils.utils import load_merged_data

df = load_merged_data()
validations(df)
models(df)





