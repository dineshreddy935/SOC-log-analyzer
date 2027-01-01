# <img src="logo.svg" width="28" alt=""> SOC Log Analyzer

Explore failed logins by source IPv4 address. Change a threshold, compare the results and export a report. The dashboard runs in your browser with no dependencies or log uploads.

[Try the demo](https://dineshreddy935.github.io/SOC-log-analyzer/) · [Downloads](https://github.com/dineshreddy935/SOC-log-analyzer/releases) · [Contribute](CONTRIBUTING.md)

![Demo showing 19 failures across five addresses, three flagged](dashboard.png)

## First exercise

1. Open the demo or download the repository and double-click **index.html**.
2. Change **Flag at** from 3 to 6. Only 192.0.2.10 remains flagged because it has eight failures.
3. Load **sample_ssh.log.txt** and set the threshold to 3. Four events produce three failures and one flagged address. The accepted login is ignored.
4. Choose CSV or JSON. Reports include all matching addresses, even when the chart shows only the top 50.

Use UTF-8 files up to 5 MiB in the browser. For larger files use the Python command line below. Both tools recognize common OpenSSH sshd and sshd-session Failed password and Failed publickey lines, including invalid users. Other SSH messages are ignored. This is a learning tool, not a complete authentication audit.

## Command line

    python analyzer.py sample_ssh.log.txt --output ssh.csv
    python analyzer.py sample_logs.txt --threshold 4 --output report.json

Choose a new output filename each time. Reports contain IP addresses. Keep them private.

## Windows

The optional unsigned Windows launcher embeds the same dashboard. It writes dashboard.html under %LOCALAPPDATA%\SOCLogAnalyzer and opens your default browser. To build from source on Windows with .NET Framework 4.x, run ./build.ps1 in PowerShell. You can also open index.html directly without running an executable.

## Sample log format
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

