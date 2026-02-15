# Assignment 8 - Full Web Application Testing Report

Student project: Full Testing Cycle
Execution date: 2026-02-15
Target website: https://www.saucedemo.com/

## 1. Selected Website and Description
SauceDemo is a public demo e-commerce web application for testing UI flows such as authentication, product browsing, cart, and checkout.

## 2. Test Strategy and Risk-Based Reasoning
Scope covered manual smoke testing, manual regression testing, and automated UI testing.

Key risk areas selected:
- Login and access control: if broken, all business flows are blocked.
- Product/cart operations: core purchase intent depends on these actions.
- Checkout validation: bad input handling can prevent order completion.
- Cross-browser behavior: rendering/interaction issues between Chromium and Firefox.
- Responsive behavior: usability on desktop and mobile viewports.

Out of scope:
- Performance/stress/security testing.
- Penetration testing and destructive actions.

## 3. Smoke Testing Results (Manual)
Smoke suite file: `docs/smoke-test-suite.md`
- Total checks: 12
- Passed: 12
- Failed: 0
- Result: Build is stable for deeper regression testing.

## 4. Regression Testing Results (Manual)
Regression suite file: `docs/regression-test-suite.md`
- Total test cases: 30
- Passed: 30
- Failed: 0
- Includes: positive, negative, boundary, cross-browser sanity, responsive checks.

## 5. Automation Approach and Coverage
Tool: Playwright for Python + Pytest

Automation implementation:
- Smoke tests: 5 (`tests/test_smoke.py`)
- Regression tests: 6 (`tests/test_regression.py`)
- Negative/validation tests: 3 (`tests/test_negative.py`)
- Total automated test definitions: 14

Execution environments:
- Chromium (desktop)
- Firefox (desktop)
- Mobile Chrome (Pixel 5 emulation)

Automated run output summary:
- Total executions: 42 (14 tests x 3 browser/device contexts)
- Passed: 40
- Skipped: 2 (mobile-only check skipped in non-mobile contexts)
- Failed: 0

## 6. Execution Logs and HTML Report
- Execution logs: `execution-logs/pytest-run.log`
- HTML report: `playwright-report/index.html`

These artifacts contain full test names and pass/fail evidence.

## 7. Bug Report
No bugs found.

Explanation:
- Critical user journeys (login, cart, checkout, logout) worked consistently.
- Negative validations showed expected error handling.
- Cross-browser and responsive sanity checks were stable for tested scenarios.

## 8. Conclusion and Quality Assessment
The tested SauceDemo build is functionally stable for the covered scope.

Quality assessment:
- Smoke readiness: Good
- Regression stability: Good
- Validation behavior: Good
- Cross-browser sanity: Good
- Responsive sanity: Good

Overall quality status: Acceptable for release in the tested scope.
