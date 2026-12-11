\# Flash Log Doctor
[![PyPI](https://img.shields.io/pypi/v/flash-log-doctor)](https://pypi.org/project/flash-log-doctor/)
[![Python](https://img.shields.io/pypi/pyversions/flash-log-doctor)](https://pypi.org/project/flash-log-doctor/)


Paste an embedded boot/flash log, get the cause and the fix. Offline, instant, no AI, no account.



\## Example



&#x20;   $ python doctor.py fixtures/brownout.log

&#x20;   \[95%] Brownout: the power supply collapses, this is not a code bug

&#x20;     line 6: Brownout detector was triggered

&#x20;     -> Use a short, good-quality USB cable plugged directly into the PC (no hub).



## Install

Requires Python 3.11+.

    pip install flash-log-doctor
    flash-log-doctor your-log.txt



\## Supported problems



\- ESP32 brownout (power supply)

\- esptool "Timed out waiting for packet header"

\- ESP32 CPU panic (LoadProhibited / StoreProhibited)

\- FreeRTOS task stack overflow



\## Add a rule



Rules live in `rules/rules.toml`. Add a `\[\[rule]]` block and a sample log in `fixtures/`, then open a pull request.

