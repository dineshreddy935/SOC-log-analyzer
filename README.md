# SOC-log-analyzer

Count failed logins by IPv4 address in a UTF-8 text file. This beginner exercise uses only the Python standard library. Tested with Python 3.13.

## Try the sample

From the project directory, run the following commands.

    python analyzer.py
    python analyzer.py sample_logs.txt --threshold 4
    python -m unittest -v

The sample has seven events and five failed logins. With the default threshold of three, 203.0.113.10 is flagged for three attempts and 198.51.100.5 stays below the threshold with two. At four, neither address is flagged.

## Analyze your own file

    python analyzer.py "my logs.txt" --threshold 5

Use one event per line, for example

    2026-10-11 09:01:10 [FAILED LOGIN] user=admin ip=203.0.113.10

Every nonblank line counts as an event. A failure needs the exact marker above followed by one whitespace-separated ip= field with a valid IPv4 address. The skipped count reports failures with missing, invalid or multiple addresses. IPv6 is unsupported.

Counts cover the whole file. A flag indicates repeated failures, which can also result from mistyped passwords or shared networks. Check timestamps and account context before drawing conclusions.

Keep real logs private. Use synthetic examples for bug reports and include the command, expected result and actual result.
