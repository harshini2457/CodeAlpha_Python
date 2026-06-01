# CodeAlpha Python Projects

A collection of Python projects covering various programming concepts including chatbots, games, financial tracking, and file automation.

## Projects Overview

### 1. Basic ChatBot
A simple rule-based chatbot that responds to user input using if-elif logic.

**Features:**
- Pattern matching for common greetings and queries
- Natural language responses
- Help functionality
- Exit command support

**Usage:**
```bash
python "Basic ChatBot/Chatbot.py"
```

**How it works:**
- Type messages to interact with AlphaBot
- Supports commands like 'hello', 'how are you', 'help', and 'bye'
- Type 'bye' or 'exit' to end the conversation

---

### 2. Hangman
A classic Hangman game where players guess letters to reveal a hidden word.

**Features:**
- User-defined 5-word word bank setup
- Real-time word display with guessed letters
- Incorrect guess counter
- Win/lose condition handling
- Input validation

**Usage:**
```bash
python Hangman/hangman.py
```

**How it works:**
1. Enter 5 words to build the game's word bank
2. Guess letters one at a time
3. You have 6 incorrect guesses to find the word
4. Win by revealing all letters before reaching the limit

---

### 3. Stock Portfolio Tracker
A financial portfolio management tool that calculates total investment value and generates reports.

**Features:**
- Add multiple stock holdings with ticker, price, and quantity
- Automatic investment value calculation
- Portfolio summary report generation
- Export results to `portfolio_summary.txt`

**Usage:**
```bash
python "Stock Portfolio Tracker/Portfolio.py"
```

**How it works:**
1. Enter stock ticker symbols (e.g., AAPL, GOOGL)
2. Input current share price for each stock
3. Enter the number of shares owned
4. Type 'done' when finished
5. View portfolio summary and saved report

**Output:**
- Console display of portfolio with individual and total values
- `portfolio_summary.txt` file with detailed breakdown

---

### 4. Task Automation
An automated script to organize JPG/JPEG files by moving them from a source folder to a destination folder.

**Features:**
- Batch file movement automation
- Case-insensitive file type detection (.jpg, .JPG, .jpeg)
- Automatic destination folder creation if needed
- Error handling for missing files or permission issues
- Success report with file count

**Usage:**
```bash
python "Task Automation/task.py"
```

**How it works:**
1. Enter the source folder path
2. Enter the destination folder path
3. The script automatically finds and moves all JPG files
4. View the completion report

---

## Requirements

- Python 3.6 or higher
- No external dependencies required

## Directory Structure

```
Python/
├── Basic ChatBot/
│   └── Chatbot.py
├── Hangman/
│   └── hangman.py
├── Stock Portfolio Tracker/
│   ├── Portfolio.py
│   └── portfolio_summary.txt
├── Task Automation/
│   └── task.py
└── README.md
```

## Getting Started

1. Navigate to the Python directory
2. Choose a project and run the corresponding `.py` file
3. Follow the on-screen prompts

## Notes

- All projects are self-contained and can run independently
- Input validation is included in all scripts
- Error handling ensures graceful failure and recovery

---

*Created as part of CodeAlpha Summer Internship Programs*
