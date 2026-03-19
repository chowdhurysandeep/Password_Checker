# 🔐 Password Checker — Password Strength Analyzer

> A Python tool to analyze password strength using **Shannon entropy**, provide improvement suggestions, and generate secure passwords.
> 
> Made by [Sandeep Prasad Chowdhury](https://github.com/chowdhurysandeep) | 🎓 Ethical Hacking Student

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Category](https://img.shields.io/badge/Category-Security%20Tool-red?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 📌 About

PassCracker evaluates how strong a password is — not just by rules ("must have a number"), but using **information-theoretic entropy**. The higher the entropy in bits, the harder the password is to brute-force.

---

## ✨ Features

- 🔢 **Entropy calculation** using Shannon's formula
- 🔍 **Character pool detection** — lowercase, uppercase, digits, special chars
- 💡 **Actionable suggestions** to improve weak passwords
- 🔑 **Secure password generator** — 12-character mixed output
- ⚡ **Zero dependencies** — pure Python standard library

---

## 📊 Strength Levels

| Entropy (bits) | Rating |
|---|---|
| < 28 | 🔴 Weak |
| 28 – 35 | 🟡 Moderate |
| 36 – 59 | 🟢 Strong |
| 60+ | ✅ Very Strong |

---

## 🚀 Usage

```bash
git clone https://github.com/chowdhurysandeep/Password_Checker.git
cd Password_Checker
python Passcracker.py
```

**Example:**

```
Enter password: hello123

Strength: Weak
Entropy: 37.60 bits

Suggestions to improve:
- Add uppercase letters
- Include special characters

Generate strong password? (y/n): y
Suggested password: R@7kLp!mXw2#
```

---

## 🧠 How It Works

```
Entropy = password_length × log₂(character_pool_size)
```

The pool size grows with each character class used. More variety = exponentially harder to crack.

---

## 🛠️ Built With

- `Python 3`
- `string` — character sets
- `math` — log₂ entropy formula
- `random` — password generation

---

## 👤 Author

**Sandeep Prasad Chowdhury**  
🔗 [LinkedIn](https://www.linkedin.com/in/sandeep-chowdhury-661a54397) · [GitHub](https://github.com/chowdhurysandeep)

---

## 📄 License

MIT License — free to use, modify, and distribute.
