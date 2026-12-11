\# Flash Log Doctor



Paste an embedded boot/flash log, get the cause and the fix. Offline, instant, no AI, no account.



\## Example



&#x20;   $ python doctor.py fixtures/brownout.log

&#x20;   \[95%] Brownout: the power supply collapses, this is not a code bug

&#x20;     line 6: Brownout detector was triggered

&#x20;     -> Use a short, good-quality USB cable plugged directly into the PC (no hub).



\## Install



Requires Python 3.11+. No dependencies.



&#x20;   git clone https://github.com/sinayokotech/flash-log-doctor.git

&#x20;   cd flash-log-doctor

&#x20;   python doctor.py your-log.txt



\## Supported problems



\- ESP32 brownout (power supply)

\- esptool "Timed out waiting for packet header"

\- ESP32 CPU panic (LoadProhibited / StoreProhibited)

\- FreeRTOS task stack overflow



\## Add a rule



Rules live in `rules/rules.toml`. Add a `\[\[rule]]` block and a sample log in `fixtures/`, then open a pull request.

