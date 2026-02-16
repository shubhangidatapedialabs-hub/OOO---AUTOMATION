# Out of Office Automation

This project automates Out of Office (OOO) replies by monitoring your email inbox and responding to senders when you are away.

## Setup

1.  **Configure Environment**:
    *   Rename `.env.example` to `.env`.
    *   Open `.env` and fill in your email details (address, password, IMAP/SMTP server settings).
    *   *Note: For Gmail, you will likely need to use an App Password.*

2.  **Dependencies**:
    *   This project uses Python's standard library, so no extra `pip install` is required.

## Usage

### Start the Automation
Run the main script to start monitoring your inbox:
```bash
python main.py
```
The script will check for new emails every minute if OOO status is enabled.

### Set OOO Status
To enable or disable the Out of Office mode, use the `set_status.py` script:

*   **Enable OOO**:
    ```bash
    python set_status.py true
    ```

*   **Disable OOO**:
    ```bash
    python set_status.py false
    ```

*   **Check Status**:
    ```bash
    python set_status.py
    ```
