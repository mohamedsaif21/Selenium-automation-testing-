# AI Chatbot Project

An intelligent chatbot application with automated testing using Selenium WebDriver and TestNG. This project includes a Python backend and a frontend interface, with comprehensive automation tests written in Java.

## Project Structure

```
AIChatbotProject/
├── backend/
│   └── app.py              # Python Flask/FastAPI backend
├── frontend/
│   └── chatbot.html        # HTML chatbot interface
├── src/
│   ├── main/java/com/chatbot/
│   │   └── App.java
│   └── test/java/com/chatbot/tests/
│       ├── BaseTest.java           # Base test class with setup
│       └── ChatbotTest.java        # Main automation tests
└── README.md
```

## Overview

This project demonstrates:
- **Backend**: Python-based chatbot service that processes user messages and returns AI responses
- **Frontend**: HTML-based chat interface with real-time message display
- **Automation**: Selenium WebDriver tests that validate chatbot functionality with multiple conversation scenarios

## Prerequisites

### Backend Requirements
- Python 3.8+
- Flask or FastAPI
- Required Python packages (see backend/requirements.txt)

### Automation Testing Requirements
- Java 11 or higher
- IntelliJ IDEA (Community or Ultimate Edition)
- Maven or Gradle
- Selenium WebDriver
- TestNG
- ChromeDriver (browser automation driver)

## Setup Instructions

### 1. Backend Setup

Navigate to the backend directory and install dependencies:

```bash
cd backend
pip install -r requirements.txt
```

### 2. Frontend Setup

The frontend is a standalone HTML file located at `frontend/chatbot.html`. No additional setup required.

### 3. Automation Testing Setup

1. **Open IntelliJ IDEA**
2. **Import the Project**:
   - File → Open → Select the AIChatbotProject directory
3. **Install Dependencies**:
   - IntelliJ will automatically download Maven dependencies (Selenium, TestNG, etc.)
   - If not automatic, run: `mvn install`

## Running the Project

### Step 1: Start the Backend Server

Open a terminal and run:

```bash
cd backend
python app.py
```

The backend will start on `http://localhost:5000` (or configured port)

**Note**: The backend serves the chatbot API and handles all AI response generation.

### Step 2: Run the Automation Tests in IntelliJ

1. **In IntelliJ IDEA**, navigate to the test class:
   - `src/test/java/com/chatbot/tests/ChatbotTest.java`

2. **Run the tests**:
   - Right-click on `ChatbotTest` class → **Run 'ChatbotTest'**
   - Or press `Ctrl+Shift+F10` (Windows)

3. **Expected Output**:
   - The automation will open ChromeDriver browser
   - It will connect to `file:///D:\Automation\AIChatbotProject\frontend\chatbot.html`
   - It will send 4 test messages to the chatbot
   - It will validate that all 4 AI responses are received

## Automation Test Details

### Test Class: ChatbotTest

The `ChatbotTest` class extends `BaseTest` and includes comprehensive automation testing for the chatbot.

#### Test Case: `testAllMessagesInOneSession()`

This test validates the complete chatbot workflow:

**Test Scenario**: Send 4 messages in one browser session and verify AI responses

**Messages Sent**:
1. **Q1**: "Hi, My name is Mohamed Saif"
2. **Q2**: "What is Selenium WebDriver?"
3. **Q3**: "What is Artificial Intelligence?"
4. **Q4**: "What is the future of AI?"

#### Key Features

1. **Slow Type Simulation** (`slowType` method)
   - Simulates human typing behavior
   - Adds 80ms delay between each character
   - Makes the chatbot interaction appear more natural

2. **AI Response Wait** (`waitForNewResponse` method)
   - Uses explicit WebDriverWait with 40-second timeout
   - Waits for new AI response messages (identified by `bg-[#eff4ff]` CSS class)
   - Ensures response is fully loaded before proceeding

3. **Message Counting**
   - Counts response messages before sending each question
   - Validates that new responses are added to the conversation
   - Final assertion checks for at least 5 total responses (4 AI responses + initial message)

#### Test Execution Flow

```
1. Initialize browser & load chatbot.html
2. For each of 4 questions:
   a. Count current AI responses
   b. Type question slowly (character by character)
   c. Press ENTER to send
   d. Wait for new AI response
   e. Wait 3 seconds between messages
3. Assert all 4 responses were received successfully
```

#### Assertions

```java
Assert.assertTrue(allReplies.size() >= 5, 
    "Expected AI responses not received");
```

This validates that:
- All 4 AI responses were generated
- Chatbot successfully processed all user inputs
- Response messages are properly displayed in the HTML interface

## Technical Details

### WebDriver Configuration (BaseTest.java)

- **Browser**: Chrome
- **Driver Setup**: Automatic ChromeDriver management
- **Local HTML Path**: `file:///D:\Automation\AIChatbotProject\frontend\chatbot.html`
- **Remote Allow Origins**: Enabled for CORS compatibility
- **Timeouts**: Implicit wait configured

### XPath for Response Detection

Response messages are identified using:
```xpath
//div[contains(@class,'bg-[#eff4ff]')]
```

This XPath targets chat response divs with the light blue background color.

### Input Box Detection

The chatbot input field is retrieved via `getInputBox()` method from BaseTest class.

## Troubleshooting

### Issue: "Element not found" in automation tests
- Ensure backend is running
- Verify chatbot.html path is accessible
- Check CSS class names match the HTML structure

### Issue: Timeouts waiting for responses
- Increase wait duration in `WebDriverWait` (currently 40 seconds)
- Verify backend is responding with AI messages
- Check network connectivity

### Issue: ChromeDriver version mismatch
- Update ChromeDriver to match your Chrome browser version
- Or use WebDriverManager dependency for automatic driver management

## Running Individual Tests

To run a specific test method:
1. Right-click on the test method → **Run** option
2. Or use: `mvn test -Dtest=ChatbotTest#testAllMessagesInOneSession`

## CI/CD Integration

To run tests in CI/CD pipeline:

```bash
mvn clean test -Dheadless=true
```

This runs tests in headless mode (no visible browser window).

## Contact & Support

For issues or questions about:
- **Backend**: Check `backend/app.py` implementation
- **Frontend**: Review `frontend/chatbot.html` markup and styling
- **Automation**: Refer to `ChatbotTest.java` test cases

## Notes

- **Execution Time**: Full test suite takes approximately 2-3 minutes (due to 80ms typing delays and wait times)
- **Browser**: Ensure Chrome/Chromium is installed
- **Ports**: Backend uses port 5000, adjust in `app.py` if needed
- **CSS Selectors**: Update XPath/CSS selectors if HTML structure changes

---

**Project Type**: Automation Testing Framework  
**Technology Stack**: Python (Backend) + Java/Selenium (Automation) + HTML/CSS (Frontend)  
**Last Updated**: May 2026
