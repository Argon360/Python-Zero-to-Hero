# Module 17: Security & Performance

## Objectives
- Secure your code against **OWASP Top 10** vulnerabilities.
- Profile and optimize slow Python code.
- Understand C-extensions (Cython).

## 1. Security Best Practices
- **Never** hardcode secrets (use `.env` files).
- Avoid **SQL Injection** by using parameterized queries.
- Sanitize all user input.

```python
# BAD: cursor.execute(f"SELECT * FROM users WHERE name='{user_input}'")
# GOOD: cursor.execute("SELECT * FROM users WHERE name=?", (user_input,))
```

## 2. Profiling & Optimization
Find the bottlenecks in your code.

```bash
python -m cProfile -s time my_script.py
```

## Exercises
1. Run a security audit on your project using a tool like `bandit`.
2. Profile a slow piece of code and optimize it using built-in functions or better algorithms.
