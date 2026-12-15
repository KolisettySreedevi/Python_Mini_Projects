import psutil
import subprocess
import time

print("Battery Alert System Started!")

while True:

    battery = psutil.sensors_battery()

    if battery is None:
        print("Battery information unavailable!")
        break

    percent = battery.percent
    plugged = battery.power_plugged

    print(f"Battery: {percent}%")

    if percent <= 30 and not plugged:

        # Notification
        subprocess.run([
            "osascript",
            "-e",
            f'display notification "{percent}% Battery Remaining! Connect Charger." with title "LOW BATTERY ALERT"'
        ])

        # Play sound for 30 seconds
        subprocess.Popen([
            "afplay",
            "-t", "30",
            "/System/Library/Sounds/Sosumi.aiff"
        ]).wait()

        print("30 Seconds Sound Completed!")

        # Wait 30 seconds after sound, then repeat
        time.sleep(30)

    else:
        print("Battery Normal / Charger Connected")
        time.sleep(60)
