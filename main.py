import os
from text_analyzer import TextAnalyzer


def print_menu():
    print("\nTEXT FILE ANALYZER ====")
    print("1. Display file")
    print("2. Backup file")
    print("3. File statistics")
    print("4. Unique words")
    print("5. Word frequency")
    print("6. Search a word")
    print("7. Extract email IDs")
    print("8. Save report")
    print("0. Exit")


def main():
    while True:
        filename = input("Enter file name:\n>> ").strip()
        if not filename:
            print("File name cannot be empty. Please try again.")
            continue
        try:
            analyzer = TextAnalyzer(filename)
            break
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found. Please try again.")
        except ValueError as err:
            print(f"Error: {err} Please provide a non-empty file.")
        except OSError as err:
            print(f"Error opening file: {err}")

    while True:
        print_menu()
        choice = input("Enter your choice:\n>> ").strip()

        if choice == "0":
            print("Exiting Text File Analyzer. Goodbye!")
            break

        elif choice == "1":
            print("\n--- File Contents ---")
            print(analyzer.display_file())

        elif choice == "2":
            backup_name = input("Enter backup file name:\n>> ").strip()
            if not backup_name:
                print("Invalid backup file name.")
                continue
            try:
                saved_path = analyzer.backup_file(backup_name)
                print(f"Backup created successfully: {saved_path}")
            except ValueError as err:
                print(f"Error: {err}")
            except OSError as err:
                print(f"Backup failed: {err}")

        elif choice == "3":
            lines, words, chars = analyzer.file_statistics()
            print(f"Lines : {lines}")
            print(f"Words : {words}")
            print(f"Characters : {chars}")

        elif choice == "4":
            unique = analyzer.unique_words()
            print(", ".join(unique) if unique else "No words found.")

        elif choice == "5":
            freq, top_five = analyzer.word_frequency()
            if not freq:
                print("No words found.")
            else:
                print("\n--- All Word Frequencies ---")
                for word, count in sorted(freq.items()):
                    print(f"{word} : {count}")
                print("\n--- Top 5 Most Frequent Words ---")
                for rank, (word, count) in enumerate(top_five, start=1):
                    print(f"{rank}. {word} ({count})")

        elif choice == "6":
            query = input("Enter word:\n>> ").strip()
            if not query:
                print("Please enter a valid word.")
                continue
            cleaned_q, count = analyzer.search_word(query)
            print(f"'{cleaned_q}' occurs {count} times.")

        elif choice == "7":
            emails = analyzer.extract_emails()
            if emails:
                for email in emails:
                    print(email)
            else:
                print("No email IDs found.")

        elif choice == "8":
            report_name = input("Enter report file name (default: report.txt):\n>> ").strip()
            if not report_name:
                report_name = "report.txt"
            try:
                saved_report = analyzer.save_report(report_name)
                print(f"Report saved successfully to '{saved_report}'.")
            except ValueError as err:
                print(f"Error: {err}")
            except OSError as err:
                print(f"Failed to save report: {err}")

        else:
            print("Invalid choice. Please enter a number from 0 to 8.")


if __name__ == "__main__":
    main()
