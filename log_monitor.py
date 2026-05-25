import os
import time

LOG_FILE = "system.log"

keywords = [
    "failed password",
    "authentication failure",
    "sudo",
    "invalid user",
    "unauthorized"
]


def monitor():

    if not os.path.exists(LOG_FILE):
        open(LOG_FILE, "w").close()

    print("Monitoring logs...")

    with open(LOG_FILE, "r") as file:

        file.seek(0, 2)

        while True:

            line = file.readline()

            if not line:
                time.sleep(0.5)
                continue

            for keyword in keywords:

                if keyword.lower() in line.lower():

                    alert = f"[ALERT] Suspicious event detected -> {line}"

                    print(alert)

                    with open("alerts.log", "a") as alert_file:
                        alert_file.write(alert)


if __name__ == "__main__":
    monitor()