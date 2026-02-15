# Smoke Test Suite - SauceDemo

Execution date: 2026-02-15
Website: https://www.saucedemo.com/
Browsers: Chromium, Firefox

| ID | Smoke Check | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| SMK-01 | Open login page | Login page loads without errors | Page loaded successfully | Pass |
| SMK-02 | Username field visible | Username input is visible and enabled | Visible and enabled | Pass |
| SMK-03 | Password field visible | Password input is visible and enabled | Visible and enabled | Pass |
| SMK-04 | Login button visible | Login button is visible and clickable | Visible and clickable | Pass |
| SMK-05 | Valid login (`standard_user`) | Redirect to inventory page | Redirect successful | Pass |
| SMK-06 | Products header appears after login | `Products` title is visible | Title visible | Pass |
| SMK-07 | Product list renders | All inventory items appear | 6 items displayed | Pass |
| SMK-08 | Add single item to cart | Cart badge updates to `1` | Badge updated to `1` | Pass |
| SMK-09 | Open cart page | Cart page opens with selected item | Cart opened correctly | Pass |
| SMK-10 | Open side menu | Burger menu opens without UI break | Menu opened correctly | Pass |
| SMK-11 | Logout from side menu | User returns to login page | Returned to login page | Pass |
| SMK-12 | Login error area for invalid creds | Error message container appears | Error shown as expected | Pass |

Summary: 12 executed, 12 passed, 0 failed.
