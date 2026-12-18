# Contributing

Thanks for helping improve the InfinitePrompt MCP client and docs.

## Reporting bugs and requesting features

Open a GitHub Issue in this repository. For bugs, include the brief you sent,
the mode used, and the full error text returned, if any. Please do not include
private or sensitive content in example briefs.

## Sending changes

1. Fork the repository and create a branch.
2. Make your change. Keep the example client dependency-free (Python standard
   library only) and keep documentation in English.
3. Run the tests: `python3 -m unittest discover -s tests`
4. Open a pull request describing what changed and why.

## Coding standard

Python code follows PEP 8. New behavior should come with a test.
