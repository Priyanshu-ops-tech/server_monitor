import time
import logging
import requests
import psutil


# -----------------------------
# Configuration
# -----------------------------

URL = URL = "http://backend:8000/health"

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
uptime_start = None

# -----------------------------
# Monitoring loop
# -----------------------------

def check_backend():
    start = time.perf_counter()

    response = requests.get(URL, timeout=3)

    end = time.perf_counter()

    response_time = end - start

    return response.status_code, response_time

def get_system_metrics():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    return cpu, ram, disk

def log_event(message, level="info"):
    if level == "info":
        logging.info(message)

    elif level == "warning":
        logging.warning(message)

    elif level == "error":
        logging.error(message)

"""def log_event(message, level):
    logging.log(level, message)"""

def format_uptime(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = int(seconds % 60)

    return f"{hours}h {minutes}m {seconds}s"

while True:

    try:
        # Measure HTTP response time
        status_code, response_time = check_backend()


        # Get system metrics
        cpu, ram, disk = get_system_metrics()

        # Backend is healthy
        if status_code == 200:

            consecutive_failures = 0

            if uptime_start is None:
               uptime_start = time.time()

            uptime = time.time() - uptime_start
            uptime = time.time() - uptime_start
            formatted_uptime = format_uptime(uptime)
            message = (
                f"Backend healthy | "
                f"Response: {response_time:.3f}s | "
                f"Uptime: {formatted_uptime} |"
                f"CPU: {cpu}% | "
                f"RAM: {ram}% | "
                f"Disk: {disk}%"
            )

            print(f"🟢 {message}")
            #logging.info(message)
            log_event(message,logging.info)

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
            #logging.warning(message)
            log_event(message,logging.WARNING)

    # Request couldn't be completed
    except requests.exceptions.RequestException:

        consecutive_failures += 1

        # Backend considered DOWN after threshold
        if consecutive_failures >= FAILURE_THRESHOLD:
            uptime_start = None
            message = (
                f"Backend DOWN | "
                f"Consecutive failures: {consecutive_failures}"
            )

            print(f"🔴 {message}")
            #logging.error(message)
            log_event(message,logging.ERROR)

        # Temporary failure
        else:

            message = (
                f"Request failed | "
                f"Consecutive failures: {consecutive_failures}"
            )

            print(f"🟡 {message}")
            #logging.warning(message)
            log_event(message,logging.WARNING)


    # Wait before the next health check
    time.sleep(CHECK_INTERVAL)
