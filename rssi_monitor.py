import subprocess
import time
import re

print("Wi-Fi Presence Detection Started...")
print("Press Ctrl+C to stop.\n")

previous_signal = None

while True:
    try:
        result = subprocess.check_output(
            "netsh wlan show interfaces",
            shell=True,
            text=True
        )

        match = re.search(r"Signal\s+:\s+(\d+)%", result)

        if match:
            signal = int(match.group(1))

            if previous_signal is not None:
                change = abs(signal - previous_signal)

                if change >= 5:
                    print(f"🔴 Disturbance Detected! Signal: {signal}%")
                else:
                    print(f"🟢 Stable. Signal: {signal}%")

            else:
                print(f"Initial Signal: {signal}%")

            previous_signal = signal

        time.sleep(1)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")
        break

    except Exception as e:
        print("Error:", e)