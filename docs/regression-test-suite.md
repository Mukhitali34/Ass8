# Regression Test Suite - SauceDemo

Execution date: 2026-02-15
Website: https://www.saucedemo.com/
Browsers: Chromium + Firefox (sanity cross-browser)
Responsive viewports: Desktop (1920x1080), Mobile (Pixel 5)

| ID | Type | Test Case | Expected Result | Status |
|---|---|---|---|---|
| REG-01 | Positive | Login with valid user | Inventory page opens | Pass |
| REG-02 | Negative | Login with wrong password | Error message displayed | Pass |
| REG-03 | Negative | Login with empty username/password | Validation error displayed | Pass |
| REG-04 | Negative | Login as `locked_out_user` | Access denied message shown | Pass |
| REG-05 | Positive | Sort products A to Z | Product names sorted ascending | Pass |
| REG-06 | Positive | Sort products Z to A | Product names sorted descending | Pass |
| REG-07 | Positive | Sort by price low to high | Cheapest item first (`$7.99`) | Pass |
| REG-08 | Positive | Sort by price high to low | Most expensive item first | Pass |
| REG-09 | Positive | Open product details page | Correct details page shown | Pass |
| REG-10 | Positive | Back to products from details | Inventory page restored | Pass |
| REG-11 | Positive | Add one item from inventory | Cart badge increments to `1` | Pass |
| REG-12 | Positive | Add multiple items | Cart badge matches count | Pass |
| REG-13 | Positive | Remove item from inventory | Item removed and badge updated | Pass |
| REG-14 | Positive | Open cart and verify item data | Name/price/qty displayed correctly | Pass |
| REG-15 | Positive | Remove item from cart page | Item disappears from cart | Pass |
| REG-16 | Positive | Continue shopping from cart | Return to inventory page | Pass |
| REG-17 | Positive | Start checkout with item in cart | Checkout step one opens | Pass |
| REG-18 | Negative | Checkout with empty first name | `First Name is required` error | Pass |
| REG-19 | Negative | Checkout with empty last name | `Last Name is required` error | Pass |
| REG-20 | Negative | Checkout with empty postal code | `Postal Code is required` error | Pass |
| REG-21 | Positive | Checkout with valid info | Checkout overview opens | Pass |
| REG-22 | Positive | Verify item + totals in overview | Totals calculated and shown | Pass |
| REG-23 | Positive | Finish checkout | Success confirmation shown | Pass |
| REG-24 | Positive | Back Home after completion | Return to inventory page | Pass |
| REG-25 | Boundary | First name length = 1 char | Accepted | Pass |
| REG-26 | Boundary | Last name length = 1 char | Accepted | Pass |
| REG-27 | Boundary | Postal code length = 3 chars | Accepted | Pass |
| REG-28 | Cross-browser sanity | Core flow on Firefox vs Chromium | Same behavior in both | Pass |
| REG-29 | Responsive | Inventory/cart on desktop viewport | Layout usable and readable | Pass |
| REG-30 | Responsive | Inventory/cart/menu on mobile viewport | Layout usable; menu and cart reachable | Pass |

Summary: 30 executed, 30 passed, 0 failed.
