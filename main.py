# To run a server:
# Windows: python main.py
# MacOS: python3 main.py'

# To test a model:
# Windows: python test_model.py
# MacOS: python3 test_model.py

# I don't know if i am correct in running in windows because
# I basically used Mac in creating this assignment. Whatever :)

from src.models import models
from src.plot_result import plots
from utils.utils import load_merged_data
from src.save_model import save_artifacts


def main():
    df = load_merged_data()
    plots(df)

    xgb_model, X_verify = models(df)
    save_artifacts(xgb_model, X_verify)

if __name__ == "__main__":
    main()
