# Functional & Smoke Testing — SauceDemo

## Test Types
| Type | When | Goal |
|---|---|---|
| Smoke | Before deep testing | Is the build basically healthy? |
| Sanity | After a small change/fix | Is that specific part working? |
| Retest | After a bug fix | Did this failing test pass now? |
| Regression | After any change | Did we break anything else? |

## Manual Test Results (SauceDemo)

| ID | Test | Test Data | Expected | Actual | Result |
|---|---|---|---|---|---|
| TC-01 | Smoke: login page loads | — | Login form visible | Login form visible | Pass|
| TC-02 | Login with valid user | standard_user / secret_sauce | Products page opens | Products page opens | Pass |
| TC-03 | Login with locked user | locked_out_user / secret_sauce | Error: "Sorry, this user has been locked out." | Error: "Sorry, this user has been locked out. | Pass |