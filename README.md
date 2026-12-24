# Flask Web Security Lab
> **⚠️ WARNING**
>
> This project contains an intentionally vulnerable web application. Use it only in an isolated testing environment. **Do not deploy it to a public server or use it in production.**

## About the Project

Injection-Lab is an educational cybersecurity project built with Python, Flask, Flask-SQLAlchemy, and SQLite.

The purpose of this project is to demonstrate common web application vulnerabilities, understand how they can be exploited in a controlled environment, and learn how to prevent them through secure coding practices. The lab contains vulnerable implementations alongside patched versions to demonstrate the differences between insecure and secure application development.

## Vulnerabilities Covered

The project focuses on the following web application security vulnerabilities:

| Vulnerability | Description |
|---|---|
| SQL Injection (SQLi) | Demonstrates how unsafe SQL queries can allow manipulation of database queries. |
| Server-Side Template Injection (SSTI) | Demonstrates the risks of processing user input as template code. |
| Command Injection | Demonstrates how unsafe system command execution can allow unintended command execution. |
| Broken Access Control / IDOR | Demonstrates the importance of verifying that users can only access resources they are authorised to access. |

Each vulnerability is explored through vulnerable code and corresponding security improvements.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Jinja2
- Pytest
- Bandit
- GitHub Actions

## Project Structure

```text
.
├── app.py
├── templates/
│   ├── ping.html
│   ├── login.html
│   ├── dashboard.html
│   └── orders.html
│   └── welcome.html
├── tests/
│   ├── conftest.py
│   ├── _test.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── pyproject.toml
└── README.md
```
## Installation

### 1. Clone the repository

```bash
git clone https://github.com/f3an0r7/injection-lab
cd injection-lab
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -e ".[dev]"
```

### 4. Configure the application

Set a development secret key through an environment variable.

**Linux / macOS:**
```bash
export SECRET_KEY="your-development-secret"
```

**Windows PowerShell:**
```powershell
$env:SECRET_KEY="your-development-secret"
```

The application uses SQLite databases for storing application data and user information.

### 5. Start the application

```bash
python app.py
```

Open the local address displayed in your terminal, usually:

```text
http://127.0.0.1:5000
```

## Running the Tests

The project uses Pytest to test application functionality and verify security improvements.

Run the complete test suite:

```bash
python -m pytest tests/ -v
```

The tests cover areas such as:

- Rejection of SQL injection attempts.
- Verification that user input is not evaluated as template code.
- Rejection of malicious command input.
- Verification of safer subprocess execution.
- Authentication and access-control behaviour, where implemented.

## Static Security Analysis

The project uses **Bandit** to perform static security analysis of Python source code.

Bandit checks for potentially insecure coding patterns, including unsafe subprocess usage and certain dangerous Python functions.

Findings can be reviewed through the GitHub Actions workflow and GitHub Code Scanning, depending on repository configuration.

Bandit is not a complete vulnerability scanner. It should be used alongside manual code review and automated security tests.

## Continuous Integration

GitHub Actions is used to automate security and testing checks.

The workflow can include:

- **Pytest:** Runs automated application and security tests.
- **Bandit:** Performs static security analysis.
- **Gitleaks:** Checks for accidentally committed secrets.

These checks help identify potential security issues during development.

## Learning Objectives

This project aims to demonstrate:

1. How common web application vulnerabilities occur.
2. How insecure input handling can affect application security.
3. How to implement parameterized SQL queries.
4. How to safely render user input in Jinja2 templates.
5. How to validate input and execute system commands safely.
6. How to implement authentication and resource ownership checks.
7. How automated testing and static analysis can support secure development.

## Disclaimer

This project is intended strictly for educational purposes and authorised security testing.

The vulnerable implementations are deliberately insecure and exist to demonstrate common application security weaknesses.

- Do not expose the application to the public internet.
- Do not use real credentials or sensitive information.
- Do not connect it to production databases or services.
- Run the application only in an isolated, controlled environment.

**The vulnerable components are not suitable for production use.**