import time
import logging
import requests
import psutil


# -----------------------------
# Configuration
# -----------------------------

URL = "http://127.0.0.1:8000/health"

FAILURE_THRESHOLD = 3
CHECK_INTERVAL = 5


# -----------------------------
# Logging configuration
# -----------------------------

logging.basicConfig(
    filename="monitor.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# -----------------------------
# Monitoring state
# -----------------------------

consecutive_failures = 0


# -----------------------------
# Monitoring loop
# -----------------------------

while True:

    try:
        # Measure HTTP response time
        start = time.perf_counter()

        response = requests.get(URL, timeout=3)

        end = time.perf_counter()

        response_time = end - start


        # Get system metrics
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage("/").percent


        # Backend is healthy
        if response.status_code == 200:

            consecutive_failures = 0

            message = (
                f"Backend healthy | "
                f"Response: {response_time:.3f}s | "
                f"CPU: {cpu}% | "
                f"RAM: {ram}% | "
                f"Disk: {disk}%"
            )

            print(f"🟢 {message}")
            logging.info(message)


        # Backend responded but returned an error
        else:

            consecutive_failures += 1

            message = (
                f"Backend returned {response.status_code} | "
                f"Failures: {consecutive_failures} | "
                f"CPU: {cpu}% | "
                f"RAM: {ram}% | "
                f"Disk: {disk}%"
            )

            print(f"🟡 {message}")
            logging.warning(message)


    # Request couldn't be completed
    except requests.exceptions.RequestException:

        consecutive_failures += 1

        # Backend considered DOWN after threshold
        if consecutive_failures >= FAILURE_THRESHOLD:

            message = (
                f"Backend DOWN | "
                f"Consecutive failures: {consecutive_failures}"
            )

            print(f"🔴 {message}")
            logging.error(message)

        # Temporary failure
        else:

            message = (
                f"Request failed | "
                f"Consecutive failures: {consecutive_failures}"
            )

            print(f"🟡 {message}")
            logging.warning(message)


    # Wait before the next health check
    time.sleep(CHECK_INTERVAL)
