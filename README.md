# 🐙 GitHub Profile Analyzer

A Python project that uses the GitHub REST API to fetch and display information about any GitHub user's profile, repositories, and programming languages.

This project was built to practice working with REST APIs, JSON data, HTTP requests, and error handling in Python.

---

## 👨‍💻 Author

Developed by **Saurav** as a personal project while learning Python APIs.

---

## ✨ Features

- 👤 Fetch GitHub user profile information
- 📦 Display public repository count
- 💻 Show programming languages used
- ⭐ Find the repository with the most stars
- 📊 Display followers and following count
- 📝 Show bio, company, location, email, and Twitter username
- ⚠️ Handles invalid usernames and network errors
- 🚫 Handles users with no public repositories

---

## 🛠️ Technologies Used

- Python
- GitHub REST API
- requests

---

## 📂 Project Structure

```
GitHub-Profile-Analyzer/
│
├── .gitignore
├── main.py              # Main application
├── requirements.txt     # Project dependencies
├── README.md            # Project documentation
└── .venv/   (ignored)
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/saurav274/GitHub-Profile-Analyzer.git
```

### 2. Navigate to the project

```bash
cd GitHub-Profile-Analyzer
```

### 3. Create a virtual environment (optional but recommended)

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the program

```bash
python main.py
```

---

## 💻 Example

```
Enter GitHub Username: torvalds

===================================
        🐙 GitHub Profile
===================================
📛 Username: torvalds
👤 Name: Linus Torvalds
📍 Location: Portland, OR
📦 Public Repos: 8
👥 Followers: 250000+
➡️ Following: 0

💻 Languages Used
-------------------------
C: 5
Python: 2

Top Repo
-------------------------
Repo Name: linux
Total Stars: 200000+
Language Used: C
License: GPL-2.0
```

---

## 📚 What I Learned

- Making HTTP requests using the `requests` library
- Working with REST APIs
- Parsing JSON responses
- Handling exceptions and API errors
- Processing and sorting data using dictionaries and lists
- Using Python functions like `max()`, `sorted()`, and `lambda`

---

## 🤝 Contributing

Suggestions and improvements are always welcome.