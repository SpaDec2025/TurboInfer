import subprocess
import re
import time
from threading import Thread


class DurationLogger:
    def __init__(self, ip):
        self.ip = ip  # Device IP address
        self.duration_value = 0  # Initialize Duration value to 0

    def collect_duration_data(self):
        print("Collect_duration_data started...")  # Confirm thread startup
        # Use adb logcat to stream logs and extract the numeric value after "Duration"
        # For iterative mlc-chat inference training:
        #pattern = re.compile(r'duration[:\s]+(\d+\.\d+)')
        # For tuning mlc-chat with a pre-trained model:
        pattern = re.compile(r'Duration\s+(\d+\.\d+)')

        # Start adb logcat to capture logs in real time
        process = subprocess.Popen(['adb', '-s', self.ip, 'logcat'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        try:
            while True:
                line = process.stdout.readline()
                if not line:
                    break  # Exit if there is no new output
                # Use 'ignore' to skip undecodable characters
                line = line.decode('utf-8', errors='ignore').strip()  # Decode and trim whitespace
                # Find lines containing "Duration"
                match = pattern.search(line)
                if match:
                    # Extract and update Duration value
                    self.duration_value = float(match.group(1))
                    print(f"Found Duration value: {self.duration_value}")
                #time.sleep(0.1)
        except KeyboardInterrupt:
            print("\nTerminating duration data collection.")
        finally:
            process.terminate()

    def start(self):
        # Start a thread to collect "Duration" data in real time
        th_duration = Thread(target=self.collect_duration_data)
        th_duration.start()

    def getDuration(self):
        # Get current Duration value
        return self.duration_value

'''
# Example usage
if __name__ == "__main__":
    ip = '10.29.133.129'  # Android device IP address
    duration_logger = DurationLogger(ip)

    # Start Duration data collection
    duration_logger.start()

    # Main loop: print current Duration value once per second
    try:
        while True:
            current_duration = duration_logger.getDuration()
            print(f"Current Duration value: {current_duration}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Terminating the program.")
'''