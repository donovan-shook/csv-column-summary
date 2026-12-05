# CSV Column Summary

Count filled and blank cells in each column of a CSV export. The script reads the file locally with Python 3 and prints JSON.

## Usage

```sh
python3 csv_column_summary.py export.csv
```

Use a UTF-8 CSV with column names in the first row. The summary includes a total row count. It skips blank lines and counts cells containing only whitespace as blank.

[MIT License](LICENSE)
