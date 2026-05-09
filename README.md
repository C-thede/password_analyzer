# Password Strength Analyzer
A Python desktop application that analyzes the strength of passwords, built as the final project for my Python 1 course.

## About
Weak passwords are among the most common attack vectors in cybersecurity. This tool helps users understand what components make a password strong or weak by scoring it across several factors -- length, character variety, and similarity to commonly used passwords.
This project was built with a focus on modular design, user input validation, analysis, file handling, and a GUI.

## Features
- Scores passwords from 0-100 across three factors
- Flags commonly used patterns (e.g. "password", "123456")
- Gives specific feedback to strengthen the user's password
- Saves analysis history to a local txt file
- User friendly GUI

## Requirements
- Python 3
- No third-party packages
- Linux users may need to install Tkinter separately

```bash
sudo apt install python3-tk
```

## How to Run
```
git clone https://github.com/C-thede/password_analyzer.git
cd password_analyzer
python main.py
```

## How to Run Tests
```bash
python -m unittest test_analyzer
```
