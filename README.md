pip install -r requirements.txt
set PYTHONPATH=%CD%
pytest tests/ --html=report.html --self-contained-html
