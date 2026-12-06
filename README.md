# Text File Analyzer
Text File Analyzer is a menu-driven Python command-line application that reads a plain-text file, creates safe backups without overwriting the original file, computes line, word, and character counts, lists unique words alphabetically, tracks word frequencies and top 5 words, searches for specific words, extracts email addresses using regular expressions, and saves timestamped analysis reports.

---

## Features & Menu Options

| Option | Feature | Description |
| :---: | :--- | :--- |
| **1** | **Display File** | Reads and prints the full content of the target text file. |
| **2** | **Backup File** | Copies the original file to a user-specified backup filename (never overwrites the original). |
| **3** | **File Statistics** | Counts total lines, cleaned words, and characters (including spaces and newlines). |
| **4** | **Unique Words** | Lists all unique cleaned words sorted in alphabetical order. |
| **5** | **Word Frequency** | Displays the frequency of every word and highlights the top 5 most frequent words. |
| **6** | **Search a Word** | Searches for a specific word (case-insensitive) and shows its occurrence count. |
| **7** | **Extract Email IDs** | Extracts all valid email addresses from the text using regular expressions (`re`). |
| **8** | **Save Report** | Saves all analysis results along with the current date and time (`datetime`) to a report file. |
| **0** | **Exit** | Exits the application safely. |

---

## Text Cleaning & Counting Rules

* **Email Removal:** Email IDs are stripped from the text before splitting into words.
* **Case Insensitivity:** Uppercase and lowercase variants (e.g., `Python` and `python`) are treated as the same word.
* **Punctuation Stripping:** Leading and trailing punctuation marks around words are removed.
* **Character Count:** Includes all characters in the file, including spaces and newline (`\n`) characters.


## Features & Menu Options

| Option | Feature | Description |
| :---: | :--- | :--- |
| **1** | **Display File** | Reads and prints the full content of the target text file. |
| **2** | **Backup File** | Copies the original file to a user-specified backup filename (never overwrites the original). |
| **3** | **File Statistics** | Counts total lines, cleaned words, and characters (including spaces and newlines). |
| **4** | **Unique Words** | Lists all unique cleaned words sorted in alphabetical order. |
| **5** | **Word Frequency** | Displays the frequency of every word and highlights the top 5 most frequent words. |
| **6** | **Search a Word** | Searches for a specific word (case-insensitive) and shows its occurrence count. |
| **7** | **Extract Email IDs** | Extracts all valid email addresses from the text using regular expressions (`re`). |
| **8** | **Save Report** | Saves all analysis results along with the current date and time (`datetime`) to a report file. |
| **0** | **Exit** | Exits the application safely. |

---

## Text Cleaning & Counting Rules

* **Email Removal:** Email IDs are stripped from the text before splitting into words.
* **Case Insensitivity:** Uppercase and lowercase variants (e.g., `Python` and `python`) are treated as the same word.
* **Punctuation Stripping:** Leading and trailing punctuation marks around words are removed.
* **Character Count:** Includes all characters in the file, including spaces and newline (`\n`) characters.

---

## Project Structure

```text
text-file-analyzer/
├── test.utils            # test data function examples
├── main.py               # User-defined module with TextAnalyzer class & cleaning logic
├── sample.txt            # Sample input text file with paragraphs and email IDs
├── sample_backup.txt     # Backup copy generated via Option 2
├── how to run            # steps to follow runn
└── README.md             # Project documentation
