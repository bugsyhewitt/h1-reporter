# Security findings

**Total findings:** 1

## Finding 1: SQL injection in login form

**Severity:** HIGH

### Description

The `username` parameter is concatenated directly into a SQL query, allowing an attacker to inject arbitrary SQL.

### Steps to reproduce

1. Navigate to /login
2. Submit username `admin' OR '1'='1` with any password
3. Observe authentication bypass

### Business impact

An unauthenticated attacker can bypass authentication and read or modify any record in the database.

### Evidence

```
POST /login username=admin' OR '1'='1
```
