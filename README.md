# Ass8 - SauceDemo Full Testing (Python)

## Install
```powershell
py -m pip install -r requirements.txt
py -m playwright install chromium firefox
```

## Run Automated Tests
```powershell
py -m pytest tests --html=playwright-report\index.html --self-contained-html
```

## Outputs
- Console log (saved): `execution-logs/pytest-run.log`
- HTML report: `playwright-report/index.html`

## Documents
- Final report: `docs/Assignment8_Test_Report.md`
- Smoke suite: `docs/smoke-test-suite.md`
- Regression suite: `docs/regression-test-suite.md`
- Bug report: `docs/bug-report.md`
