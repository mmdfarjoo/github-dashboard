# GitHub Dashboard 🚀

A terminal-based GitHub dashboard built with **Python** and **Rich**. It uses the GitHub REST API to fetch and display public GitHub profile information and repository statistics in a clean, colorful interface.

## ✨ Features

- 👤 Display GitHub profile information
- 📊 Show profile statistics:
  - Public repositories
  - Followers
  - Following
  - Public Gists
- 📁 Display the latest updated repositories
- ⭐ Show repository stars and forks
- 💻 Display programming languages used in repositories
- 🔄 Refresh dashboard data
- 🌐 Open GitHub profiles in your web browser
- 🎨 Colorful terminal interface powered by Rich

## 🛠️ Technologies

- Python
- Requests
- Rich
- GitHub REST API

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/mmdfarjoo/github-dashboard.git
cd github-dashboard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Usage

Run the application:

```bash
python main.py
```

Enter a GitHub username when prompted to view the dashboard.

## 📂 Project Structure

```text
github-dashboard/
│
├── main.py
├── requirements.txt
│
├── github/
│   ├── __init__.py
│   └── api.py
│
├── ui/
│   ├── __init__.py
│   └── dashboard.py
│
└── README.md
```

## 🔌 API

This project uses the public GitHub REST API.

No personal access token is required for basic public profile and repository information.

**Note:** Unauthenticated GitHub API requests are subject to rate limits.

## 🚧 Future Improvements

- [ ] Display GitHub contribution activity
- [ ] Show recent GitHub events
- [ ] Add repository search and filtering
- [ ] Support GitHub authentication
- [ ] Improve error handling
- [ ] Add more detailed repository statistics

## 👨‍💻 Author

**Mohammad Reza Farjoo**

- GitHub: [@mmdfarjoo](https://github.com/mmdfarjoo)

---

⭐ If you find this project useful, consider giving it a star!

