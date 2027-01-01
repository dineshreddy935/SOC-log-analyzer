# Contributing

Try the sample exercise in the README. If it behaves differently, open an issue with the expected result, actual result, OS and Python or browser version. Only share synthetic events using documentation addresses such as 192.0.2.8. Never attach real logs or customer data.

For code changes, fork the repository, create a branch, add a small regression test and submit a pull request explaining the behavior. Run these commands from the repository root.

    python -m unittest -v
    node test_dashboard.cjs

For parser changes, check both the Python and browser implementations against the same synthetic input. For UI changes, check keyboard operation and narrow screens. Include before and after screenshots with demo data only.
