# Maincrafts Internship Task 2 - Model Comparison

This project enhances the California Housing regression baseline with feature scaling, multiple regression models, objective performance comparison, visual validation, and saved-model reuse.

## Models

- Linear Regression with StandardScaler
- Ridge Regression with StandardScaler
- Decision Tree Regressor

Scaling is fitted inside the Linear and Ridge pipelines using training data only. This avoids test-set leakage.

## Run the project

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run_notebook.py
python generate_report.py
```

The notebook can also be opened in VS Code with the Python and Jupyter extensions. Select `.venv\Scripts\python.exe` as the kernel and choose Run All.

The California Housing dataset downloads automatically through scikit-learn on first execution.

## Deliverables

- `AI_ML_Task2_Model_Comparison.ipynb` - executed notebook
- `Task2_Model_Comparison_Report.pdf` - 2-page report
- `artifacts/model_comparison.csv` - performance comparison table
- `artifacts/model_comparison.png` - metric comparison chart
- `artifacts/best_model_diagnostics.png` - actual-vs-predicted and residual plots
- `best_california_housing_model.joblib` - saved best model bundle
- `requirements.txt` - pinned environment dependencies
