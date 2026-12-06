# Campus Lost and Found

A campus lost and found prototype with a Django web interface and a Python terminal interface. Users can submit lost or found reports, browse reports and search by item name, description or location. The terminal interface additionally supports marking items as returned.

## Setup

Use a Python version compatible with the Django version pinned in `requirements.txt`. From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py shell -c "from config.permissions import create_groups; create_groups()"
.\.venv\Scripts\python.exe manage.py runserver
```

Open these pages in a browser:
- Main Page: http://127.0.0.1:8000/
- Reports: http://127.0.0.1:8000/reports/
- Submit: http://127.0.0.1:8000/reports/submit/
- Register: http://127.0.0.1:8000/accounts/signup/
- Log in: http://127.0.0.1:8000/accounts/login/

For the terminal interface, run `.\.venv\Scripts\python.exe main.py` from the repository root instead.

## Testing

```powershell
.\.venv\Scripts\python.exe manage.py test -v 2
```

Tests cover report validation, SQLite storage, keyword search, return status, report submission and filtering, registration, login, group membership and home page navigation. Report tests redirect the separate SQLite database to a temporary file; Django manages a separate test database for authentication. The Django test client exercises HTTP requests, views, templates and storage, but does not run a real browser.

For manual end-to-end testing, start the server, register a new test account, verify valid and invalid login attempts, submit lost and found items, search by keyword, filter by report type and reload the report list to verify persistence. Run the terminal interface to mark an item as returned and verify that the updated status appears on the website.

## Testing Results

| Test Suite | Passed | Total |
|---|---:|---:|
| Authentication | 8 | 8 |
| Database operations | 6 | 6 |
| Report integration | 7 | 7 |
| Homepage navigation | 1 | 1 |
| Manual end-to-end testing | 14 | 14 |
| Total | 36 | 36 |

Automated and manual testing identified five defects, which were corrected and verified through regression testing.

Defect reports and testing evidence are in GitHub issues #15, #16, #17, #19 and #20. Manual end-to-end testing results are in issue #18.

## Current limitations
The prototype uses keyword search rather than automatic ranked matching. Report return status can be updated through the terminal interface. Group membership exists, but the report routes do not currently enforce role-based access. Report editing, deletion, notifications and ownership claim management are not implemented in the current version. This is a local classroom prototype, not a production deployment.