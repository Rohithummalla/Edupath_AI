# EduPath AI — College Major Project
Bilingual career/education guidance prototype for students in Telangana and Andhra Pradesh after 10th and Intermediate.

## Quick setup (Windows)
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Optional API: `uvicorn api.main:app --reload` then visit http://127.0.0.1:8000/docs
Tests: `pytest`
Optional ML demo: `python ml/train_demo.py`

## Important academic disclaimer
Course/fee/eligibility values in this starter are illustrative sample records, not official facts. Verify them against official sources before using with real students. Recommendations are advisory and not admission decisions. The small synthetic ML dataset is for demonstrating a pipeline only, not for real student decisions.
