import os
import re
import shutil
from datetime import datetime

EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")


class TextAnalyzer:
    def __init__(self, filepath):
        self.filepath = os.path.abspath(filepath)
        if not os.path.isfile(self.filepath):
            raise FileNotFoundError(f"File not found: {filepath}")

        with open(self.filepath, "r", encoding="utf-8") as f:
            self.content = f.read()

        if len(self.content) == 0 or len(self.content.strip()) == 0:
            raise ValueError("File is empty.")

    def display_file(self):
        return self.content

    def backup_file(self, backup_filepath):
        clean_target = backup_filepath.strip()
        if not clean_target:
            raise ValueError("Backup file name cannot be empty.")

        abs_target = os.path.abspath(clean_target)
        if abs_target == self.filepath:
            raise ValueError("Cannot overwrite the original file.")

        parent_dir = os.path.dirname(abs_target)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        shutil.copy2(self.filepath, abs_target)
        return clean_target

    def extract_emails(self):
        return EMAIL_PATTERN.findall(self.content)

    def _clean_words(self):
        text_without_emails = EMAIL_PATTERN.sub(" ", self.content)
        words = []
        for raw_token in text_without_emails.split():
            cleaned = re.sub(r"^[^A-Za-z0-9]+|[^A-Za-z0-9]+$", "", raw_token).lower()
            if cleaned:
                words.append(cleaned)
        return words

    def file_statistics(self):
        lines = len(self.content.splitlines())
        words = len(self._clean_words())
        chars = len(self.content)
        return lines, words, chars

    def unique_words(self):
        return sorted(set(self._clean_words()))

    def word_frequency(self):
        freq = {}
        for word in self._clean_words():
            freq[word] = freq.get(word, 0) + 1

        top_five = sorted(freq.items(), key=lambda item: (-item[1], item[0]))[:5]
        return freq, top_five

    def search_word(self, query):
        cleaned_query = re.sub(r"^[^A-Za-z0-9]+|[^A-Za-z0-9]+$", "", query.strip()).lower()
        if not cleaned_query:
            return query.strip().lower(), 0
        count = sum(1 for word in self._clean_words() if word == cleaned_query)
        return cleaned_query, count

    def build_report(self):
        lines, words, chars = self.file_statistics()
        unique = self.unique_words()
        freq, top_five = self.word_frequency()
        emails = self.extract_emails()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        report_lines = [
            "TEXT FILE ANALYZER REPORT",
            f"Generated On : {timestamp}",
            f"Source File  : {os.path.basename(self.filepath)}",
            "=" * 40,
            "FILE STATISTICS",
            f"Lines        : {lines}",
            f"Words        : {words}",
            f"Characters   : {chars}",
            "",
            "UNIQUE WORDS (ALPHABETICAL)",
            ", ".join(unique) if unique else "None",
            "",
            "TOP 5 MOST FREQUENT WORDS",
        ]

        if top_five:
            for rank, (w, c) in enumerate(top_five, start=1):
                report_lines.append(f"{rank}. {w} : {c}")
        else:
            report_lines.append("None")

        report_lines.extend(["", "ALL WORD FREQUENCIES"])
        if freq:
            for w, c in sorted(freq.items()):
                report_lines.append(f"{w} : {c}")
        else:
            report_lines.append("None")

        report_lines.extend(["", "EXTRACTED EMAIL IDS"])
        if emails:
            for em in emails:
                report_lines.append(em)
        else:
            report_lines.append("None")

        return "\n".join(report_lines)

    def save_report(self, report_filepath):
        clean_target = report_filepath.strip()
        if not clean_target:
            raise ValueError("Report file name cannot be empty.")

        abs_target = os.path.abspath(clean_target)
        if abs_target == self.filepath:
            raise ValueError("Cannot overwrite the original file.")

        parent_dir = os.path.dirname(abs_target)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        report_text = self.build_report()
        with open(abs_target, "w", encoding="utf-8") as f:
            f.write(report_text)

        return clean_target
