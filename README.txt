This is a Python-based command-line tool that scans files and directories for common patterns indicating hardcoded secrets.

The program uses regular expressions to identify potentially exposed credentials, passwords, API keys, tokens, and private keys.

## Requirements

- Python 3.8 or newer
- No external libraries required

## Features

- Scans individual files.
- Scans directories and subdirectories.
- Detects API keys.
- Detects hardcoded passwords.
- Detects authentication tokens.
- Detects private key headers.
- Reports filenames and line numbers.
- Uses logging to report errors.
- Provides a command-line interface using argparse.

## Detection Logic

The program uses regular expressions to search for common secret patterns.

### API Keys
Looks for assignments containing API key identifiers, such as API_KEY or api-key.

### Passwords
Looks for variables named password, passwd, or pwd that contain assigned string values.

### Tokens
Searches for access tokens, authentication tokens, and client secrets.

### Private Keys
Searches for recognizable PEM private key headers.

### Additional Patterns
Also checks for recognizable AWS, GitHub, Slack, and Stripe credential formats.

## How to Run

Scan an individual file:

python secret_scanner.py config.py



ALSO: Sorry for quality of the recording. GitHub has a file size limit, and a 1 minute clip above 480p will not allow me to upload. I apologize.