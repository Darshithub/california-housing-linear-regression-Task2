from pathlib import Path
from nbformat import read, write
from nbclient import NotebookClient

root = Path(__file__).resolve().parent
notebook_path = root / 'AI_ML_Task2_Model_Comparison.ipynb'
with notebook_path.open(encoding='utf-8') as f:
    notebook = read(f, as_version=4)
NotebookClient(notebook, timeout=600, kernel_name='python3', resources={'metadata': {'path': str(root)}}).execute()
with notebook_path.open('w', encoding='utf-8') as f:
    write(notebook, f)
print('Notebook executed successfully.')
