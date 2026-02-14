# Log Analyzer Tool (Python CLI)

A simple command-line tool to analyze logs and report error frequency.

## Features
- Counts log levels (INFO/WARN/ERROR)
- Optional filter by level
- Shows top N repeated messages

## Usage
Analyze all levels:
```bash
python3 log_analyzer.py --file sample.log
