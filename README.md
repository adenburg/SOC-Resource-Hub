# SOC Resource Hub — Version 0.6

This Python desktop application is designed to bring commonly used security investigation resources into one place. It works as a resource launcher for SOC learners and analysts to make investigations effortless and less time consuming.

## Features

- Home dashboard with ten investigation categories.
- Category workspaces displayed inside the main application window.
- Back to Home button on the left side of the workspace header.
- URL and IP analysis shortcuts.
- Local file hash calculation.
- Resource search, favourites and investigation history.
- IOC validation and external resource links.
- User guide.
- No sound effects.

## Requirements

- Windows 10 or Windows 11
- Python 3.10 or newer
- Internet connection to open external websites

## Run the application

1. Download or clone this repository.
2. Open the `SOC_Resource_Hub_V0.6` folder.
3. Install the required dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python main.py
   ```

On Windows, you can alternatively double-click `SETUP_AND_RUN.bat` to install the dependency and launch the application.

**Important:** Run `main.py`. The other Python files and folders are imported by the application and must remain in their original locations. Do not copy only `main.py` or `ui/app.py` to another computer.

## Project structure

```text
SOC_Resource_Hub_V0.6/
├── main.py
├── config.py
├── requirements.txt
├── RUN_APP.bat
├── SETUP_AND_RUN.bat
├── core/
│   ├── __init__.py
│   ├── investigations.py
│   └── storage.py
├── data/
│   ├── __init__.py
│   └── resources.py
└── ui/
    ├── __init__.py
    ├── app.py
    ├── components.py
    └── guide.py
```

## Privacy and limitations

File hashes are calculated locally; file contents are not uploaded by the hash calculation feature. When an IOC or hash is opened through an external website, the relevant indicator is sent to that website. Do not submit confidential indicators without authorisation.

This project is a resource hub and launcher. It is not a SIEM, automated malware sandbox, or API-based threat-intelligence platform.

## Developer

Adeena Ali

## License

No open-source license is included. Unless the original code owner has authorised you to license and redistribute the code, do not add an MIT or other open-source license. Without a license, normal copyright restrictions apply.
