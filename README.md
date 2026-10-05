#AI Chatbot Project

An AI chatbot application with a Python backend, HTML frontend, and automated end-to-end testing using **Selenium WebDriver** and **TestNG**.

The project demonstrates how a chatbot can be developed and validated through browser automation, including multi-message conversations and AI response verification.

---

## 📌 Project Overview

The project consists of three main components:

* **Backend** — Python-based chatbot service that processes user messages and generates responses.
* **Frontend** — HTML-based chatbot interface for user interaction.
* **Automation** — Java-based Selenium and TestNG framework for testing the chatbot through a real browser.

### Tech Stack

| Component          | Technology            |
| ------------------ | --------------------- |
| Backend            | Python                |
| Backend Framework  | Flask / FastAPI       |
| Frontend           | HTML, CSS, JavaScript |
| Automation         | Java                  |
| Browser Automation | Selenium WebDriver    |
| Testing Framework  | TestNG                |
| Build Tool         | Maven / Gradle        |
| Browser            | Google Chrome         |
| IDE                | IntelliJ IDEA         |

---

## 📁 Project Structure

```text
AIChatbotProject/
│
├── backend/
│   ├── app.py
│   └── requirements.txt
│
├── frontend/
│   └── chatbot.html
│
├── src/
│   ├── main/
│   │   └── java/
│   │       └── com/
│   │           └── chatbot/
│   │               └── App.java
│   │
│   └── test/
│       └── java/
│           └── com/
│               └── chatbot/
│                   └── tests/
│                       ├── BaseTest.java
│                       └── ChatbotTest.java
│
└── README.md
```

---

## ⚙️ Prerequisites

Make sure the following software is installed before running the project.

### Backend

* Python 3.8+
* Flask or FastAPI
* pip

### Automation

* Java 11+
* Maven or Gradle
* IntelliJ IDEA
* Google Chrome
* Selenium WebDriver
* TestNG

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd AIChatbotProject
```

### 2. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

Return to the project root:

```bash
cd ..
```

### 3. Open the Project

Open the `AIChatbotProject` directory in **IntelliJ IDEA**.

If the project uses Maven, IntelliJ will automatically load the required dependencies.

You can also run:

```bash
mvn install
```

---

## ▶️ Running the Application

### Step 1 — Start the Backend

Open a terminal and run:

```bash
cd backend
python app.py
```

The backend will start on:

```text
http://localhost:5000
```

> The port may vary depending on the configuration in `app.py`.

---

### Step 2 — Open the Frontend

The chatbot interface is located at:

```text
frontend/chatbot.html
```

The automation tests load this HTML file directly in Google Chrome.

---

## 🧪 Running Automation Tests

Open the following test class in IntelliJ IDEA:

```text
src/test/java/com/chatbot/tests/ChatbotTest.java
```

Right-click the class and select:

**Run `ChatbotTest`**

Or use the keyboard shortcut:

```text
Ctrl + Shift + F10
```

### Maven

To run the complete test suite:

```bash
mvn test
```

To run the specific chatbot test:

```bash
mvn test -Dtest=ChatbotTest#testAllMessagesInOneSession
```

---

## 🔍 Automation Test Scenario

The main test method is:

```java
testAllMessagesInOneSession()
```

It validates the chatbot using a single browser session.

### Test Messages

The test sends the following four messages:

1. `Hi, My name is Mohamed Saif`
2. `What is Selenium WebDriver?`
3. `What is Artificial Intelligence?`
4. `What is the future of AI?`

For every message, the test:

1. Opens the chatbot.
2. Counts the existing AI responses.
3. Types the message character by character.
4. Sends the message.
5. Waits for a new AI response.
6. Verifies that the response was displayed.
7. Continues with the next message.

---

## 🔄 Test Execution Flow

```text
Start
  │
  ▼
Initialize Chrome WebDriver
  │
  ▼
Load chatbot.html
  │
  ▼
Send Question 1
  │
  ▼
Wait for AI Response
  │
  ▼
Send Question 2
  │
  ▼
Wait for AI Response
  │
  ▼
Send Question 3
  │
  ▼
Wait for AI Response
  │
  ▼
Send Question 4
  │
  ▼
Wait for AI Response
  │
  ▼
Validate Responses
  │
  ▼
Test Complete
```

---

## 🧩 Key Automation Features

### Slow Typing

The `slowType()` method simulates human typing by adding a short delay between characters.

```text
Typing delay: 80 ms per character
```

This makes the automated interaction behave more like a real user.

---

### Explicit Response Wait

The `waitForNewResponse()` method uses Selenium's `WebDriverWait` to wait for a new chatbot response.

```text
Timeout: 40 seconds
```

This prevents the test from continuing before the AI response has finished loading.

---

### Response Validation

Before sending each question, the test counts the existing AI responses.

After sending the message, it waits until a new response appears.

The final assertion verifies that the expected responses were received successfully.

```java
Assert.assertTrue(
    allReplies.size() >= 5,
    "Expected AI responses not received"
);
```

---

## 🛠️ WebDriver Configuration

The WebDriver configuration is handled by:

```text
BaseTest.java
```

### Configuration

| Setting        | Value                   |
| -------------- | ----------------------- |
| Browser        | Google Chrome           |
| Driver         | ChromeDriver            |
| WebDriver Wait | 40 seconds              |
| Typing Delay   | 80 ms                   |
| Frontend       | `frontend/chatbot.html` |
| Backend        | `http://localhost:5000` |

ChromeDriver should be compatible with the installed Chrome browser version.

If WebDriverManager is configured in the project, the driver can be managed automatically.

---

## 🎯 Element Detection

### AI Response

The automation identifies chatbot responses using the following XPath:

```xpath
//div[contains(@class,'bg-[#eff4ff]')]
```

This selector targets the chatbot response elements using their light-blue background class.

### Input Field

The chatbot input field is accessed through the:

```java
getInputBox()
```

method defined in `BaseTest.java`.

> If the frontend HTML structure or CSS classes change, the Selenium selectors may need to be updated.

---

## 🐛 Troubleshooting

### Element Not Found

If Selenium cannot find an element:

* Make sure the frontend HTML file exists.
* Verify the CSS selectors or XPath.
* Check that the chatbot page has loaded correctly.
* Make sure the backend is running.

---

### Response Timeout

If the test fails while waiting for an AI response:

* Confirm that the backend is running.
* Verify the backend API is responding.
* Check the browser console for errors.
* Increase the `WebDriverWait` timeout if required.

---

### ChromeDriver Error

If ChromeDriver is incompatible with Chrome:

* Update ChromeDriver.
* Update Google Chrome.
* Use WebDriverManager for automatic driver management.

---

## 🤖 CI/CD

The automation tests can be integrated into a CI/CD pipeline.

For example:

```bash
mvn clean test -Dheadless=true
```

This allows the tests to run without opening a visible browser window when headless configuration is supported by the test framework.

---

## 📊 Expected Test Result

A successful test run should:

* Launch Chrome.
* Load the chatbot interface.
* Send all four test messages.
* Receive AI responses for each message.
* Validate the responses.
* Complete without Selenium assertion failures.

Example:

```text
Tests run: 1
Failures: 0
Errors: 0
Skipped: 0
```

---

## 📌 Important Notes

* Start the backend before running the Selenium tests.
* Google Chrome must be installed.
* ChromeDriver must be compatible with the installed Chrome version.
* The backend port should match the frontend configuration.
* Selenium selectors may need updates if the chatbot UI changes.
* The complete test may take a few minutes because of typing delays and response wait times.

---

## 📂 Main Files

| File                       | Purpose                                |
| -------------------------- | -------------------------------------- |
| `backend/app.py`           | Chatbot backend service                |
| `backend/requirements.txt` | Python dependencies                    |
| `frontend/chatbot.html`    | Chatbot user interface                 |
| `BaseTest.java`            | Selenium WebDriver setup and utilities |
| `ChatbotTest.java`         | Chatbot automation test cases          |
| `App.java`                 | Java application entry point           |

---

## 👨‍💻 Project Information

**Project:** AI Chatbot Automation Testing Framework

**Technology Stack:**
Python · HTML/CSS/JavaScript · Java · Selenium WebDriver · TestNG

**Testing Approach:**
End-to-end browser automation

**Last Updated:** October 2026
