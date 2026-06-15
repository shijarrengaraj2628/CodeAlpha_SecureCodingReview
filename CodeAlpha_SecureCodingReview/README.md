# CodeAlpha Secure Coding Review

## Objective

The objective of this task is to perform a secure coding review on a simple Python login application and identify potential security vulnerabilities.

---

## Application Reviewed

Python Login Application

---

## Source Code

```python
users = {
    "admin": "admin123",
    "user": "password123"
}

username = input("Enter Username: ")
password = input("Enter Password: ")

if username in users and users[username] == password:
    print("Login Successful")
else:
    print("Invalid Credentials")
```

---

## Vulnerabilities Identified

### 1. Hardcoded Credentials

Usernames and passwords are directly stored in the source code.

#### Risk

If the source code is exposed, attackers can easily access valid credentials.

#### Recommendation

Store credentials securely in a database and use environment variables for sensitive information.

---

### 2. Plain Text Password Storage

Passwords are stored and compared in plain text format.

#### Risk

If the system is compromised, all passwords become visible.

#### Recommendation

Use password hashing algorithms such as bcrypt or Argon2.

---

### 3. No Input Validation

The application accepts user input without validation.

#### Risk

Malicious or unexpected input may cause security issues.

#### Recommendation

Validate and sanitize all user inputs before processing.

---

### 4. No Account Lockout Mechanism

The application allows unlimited login attempts.

#### Risk

Attackers can perform brute-force attacks to guess passwords.

#### Recommendation

Implement account lockout and rate-limiting after multiple failed login attempts.

---

## Sample Output

```text
Enter Username: admin
Enter Password: admin123

Login Successful
```

---

## Security Improvements

- Remove hardcoded credentials
- Use password hashing
- Implement input validation
- Add account lockout policies
- Store credentials securely

---

## Conclusion

The reviewed application contains multiple security weaknesses. Following secure coding practices can significantly improve the security and reliability of the application.