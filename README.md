# 🤖 AI-Powered Test Case Generator

A beginner-friendly QA/Testing project that leverages **OpenAI** (or mock mode) to automatically generate **test cases** from user stories. The project demonstrates skills in **Python, QA automation, CI/CD, AI integration, and data export** — perfect for a Quality Engineer Intern portfolio.

---

## ✨ Features

- ✅ Generate **test cases** automatically from user stories.
- ✅ Supports **OpenAI API** (`gpt-4o-mini`) or **mock mode** (no API required).
- ✅ Exports test cases to **Excel (CSV)** for easy sharing.
- ✅ Uses `.env` for secure API key management.
- ✅ Schema validation to ensure structured test cases.
- ✅ Beginner-friendly CLI interface.

---

## 🛠️ Tech Stack

- **Python 3.9+**
- **OpenAI SDK** (`chat.completions`)
- **dotenv** for environment variable management
- **Pandas** for Excel/CSV export
- **Mock client** for offline/local testing

---

## 🚀 Getting Started

### 1️⃣ Clone the Repository

```sh
git clone https://github.com/<your-username>/ai-testcase-generator.git
cd ai-testcase-generator
```

### 2️⃣ Install Dependencies

```sh
pip install -r requirements.txt
```

### 3️⃣ Set Up Environment Variables

- Copy `.env.example` to `.env`.
- Add your **OpenAI API key** to the `.env` file.

### 4️⃣ Run the Application

```sh
python main.py
```

---

## 📚 Usage

1. Start the application.
2. Choose to generate test cases using OpenAI or mock mode.
3. Enter your user story when prompted.
4. Receive and review the generated test cases.
5. Export test cases to Excel (CSV) if needed.

---

## 🧪 Testing

To run tests, use the following command:

```sh
pytest
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.
2. Create a new branch (`git checkout -b feature/YourFeature`).
3. Make your changes.
4. Commit your changes (`git commit -m 'Add some feature'`).
5. Push to the branch (`git push origin feature/YourFeature`).
6. Open a pull request.