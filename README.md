# Email Extractor Utility

A Python automation tool that extracts, validates, and analyzes email addresses from text files.

## Features

- Extract emails using Regular Expressions
- Detect valid emails
- Detect invalid emails
- Identify duplicate emails
- Generate detailed reports
- Create new report files
- Rewrite existing report files
- File existence validation
- Case-insensitive duplicate detection

## Technologies Used

- Python 3
- Regular Expressions (re)
- File Handling
- Collections Counter
- OS Module

## Project Structure

```
Email-Extractor-Utility/
│
├── emscv4.py
├── sample_input.txt
├── sample_output.txt
└── README.md
```

## How to Run

1. Clone repository

```bash
git clone https://github.com/yourusername/Email-Extractor-Utility.git
```

2. Navigate to project folder

```bash
cd Email-Extractor-Utility
```

3. Run

```bash
python emscv4.py
```

## Example Input

```
Hello Team,

Contact John at john@gmail.com.

Backup contact: john@gmail.com

Support mail is support@gmail

Alice can be reached at alice@yahoo.com

Manager email: robert@company.org
```

## Example Output

```
===== VALID EMAILS =====

john@gmail.com
alice@yahoo.com
robert@company.org

===== INVALID EMAILS =====

support@gmail

===== DUPLICATES =====

john@gmail.com -> appears 2 times
```

## Time Complexity

```
O(n)
```

## Space Complexity

```
O(n)
```

## Future Enhancements

- GUI using Tkinter
- CSV Export
- Excel Export
- Email Domain Analytics
- DNS Verification
- AI-powered Email Insights

## Author

Sanjai B

B.Tech Artificial Intelligence and Data Science

Easwari Engineering College