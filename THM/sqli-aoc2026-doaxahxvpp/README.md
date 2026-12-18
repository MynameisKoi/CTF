# Let Myself In — SQL Injection

- **Room:** Let Myself In (`sqli-aoc2026-doaxahxvpp`)
- **URL:** https://tryhackme.com/room/sqli-aoc2026-doaxahxvpp
- **Difficulty:** Easy
- **Type:** Walkthrough (Advent of Cyber 2026, Day 10)
- **Tier:** Free
- **Tags:** Web, SQL Injection, Authentication Bypass, OWASP

## Scenario summary

McSkidy is holding the fort in the SOC hall while tracking the **GET Bandits**, whose latest alert targets the **Bank of Wareville Admin Portal**. The login page builds a SQL query by directly concatenating user input inside single quotes and ships a live **Query Preview** panel in the UI. By injecting a classic SQL tautology and line comment (`' OR 1=1 --`) into the username field, McSkidy bypasses authentication with no password, opens the admin dashboard, recovers the GET Bandits' **Operation Files** intel, and captures the flag.

## Summary of flags / answers

| Task | Question | Answer |
|------|----------|--------|
| Task 1, Q1 | Let's track the GET Bandits! | `(no answer needed — room intro)` |
| Task 2, Q1 | What type of vulnerability allows an attacker to manipulate SQL queries through user input? | `SQL injection` |
| Task 2, Q2 | What is the flag displayed on the admin dashboard after successfully bypassing the login? | `THM{SN34K3D_P45T_TH3_FR0NT_D00R}` |
| Task 2, Q3 | What type of SQL query defence treats user input as data rather than executable code? | `parameterised queries` |
| Task 2, Q4 | In SQL, what is the name for the `--` sequence that tells the database to ignore the rest of a line? | `comment` |

## Step-by-step walkthrough

### 1. Inspect the login portal and Query Preview

Open Task 2's green **View Site** static lab (Bank of Wareville Admin Portal). Unlike a standard blind login form, this lab includes a real-time **Query Preview** panel that displays the SQL query being constructed as you type into the `username` and `password` fields:

```sql
SELECT * FROM users WHERE username = '<username>' AND password = '<password>';
```

Typing ordinary text confirms both inputs are interpolated directly into single-quoted SQL string literals without sanitisation or binding.

### 2. Bypass authentication with a SQL injection tautology

To break out of the `username` string literal, force the `WHERE` condition to evaluate to true, and ignore the password check:

- **Username:** `' OR 1=1 --`
- **Password:** *(any value, e.g. `anything`)*

How each token alters the query:

1. `'` — closes the opening single quote around `username`.
2. `OR 1=1` — adds an always-true **tautology**, making the `WHERE` clause evaluate to true regardless of whether a valid username was supplied.
3. `--` — starts a SQL line **comment**, telling the database engine to ignore the remainder of the query (`' AND password = '...'`).

Resulting executed query:

```sql
SELECT * FROM users WHERE username = '' OR 1=1 --' AND password = 'anything';
```

### 3. Capture the admin dashboard flag

Submitting the payload logs straight into the **Admin Dashboard**, exposing the GET Bandits' **Operation Files** log and displaying the flag:

```text
THM{SN34K3D_P45T_TH3_FR0NT_D00R}
```

### 4. Remediation — Parameterised Queries (Prepared Statements)

The dashboard also contrasts the vulnerable string-concatenated query against **parameterised queries** (also called **prepared statements**):

```sql
-- Vulnerable (string interpolation):
SELECT * FROM users WHERE username = '<input>' AND password = '<input>';

-- Safe (parameterised query):
SELECT * FROM users WHERE username = ? AND password = ?;
```

With parameterised queries, the database compiles the SQL structure first and binds user inputs strictly as typed data parameters. An input like `' OR 1=1 --` is compared literally as a weird username string rather than interpreted as executable SQL syntax.

## Lessons / Pitfalls

- **Never expose SQL diagnostics in production:** A live query preview or verbose database error leak immediately hands attackers the exact quoting and query structure needed to craft a bypass.
- **Always use parameterised queries / prepared statements:** Escaping or blacklisting characters like `'` and `--` is brittle; parameter binding separates code from data by design.
- **Comment syntax nuance:** Standard SQL / SQLite / PostgreSQL accept `--`, while MySQL/MariaDB require whitespace after `--` (e.g., `-- `) or `#` for a line comment.
