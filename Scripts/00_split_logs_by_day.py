import os
from datetime import datetime

def extract_date(line):
    # Example log line date: [01/Jul/1995:00:00:01 -0400]
    try:
        date_str = line.split("[", 1)[1].split(":", 1)[0]
        # date_str: '01/Jul/1995'
        return datetime.strptime(date_str, "%d/%b/%Y").strftime("%Y-%m-%d")
    except Exception:
        return None

def process_logs(input_files, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    day_files = {}

    for file_path in input_files:
        with open(file_path, "r", encoding="latin-1") as f:
            for line in f:
                date = extract_date(line)
                if date:
                    if date not in day_files:
                        day_file_path = os.path.join(output_dir, f"{date}.log")
                        day_files[date] = open(day_file_path, "a", encoding="latin-1")
                    day_files[date].write(line)
    # Close all files
    for f in day_files.values():
        f.close()

if __name__ == "__main__":
    input_files = [
        "./data/NASA_access_log_Jul95",
        "./data/NASA_access_log_Aug95"
    ]
    output_dir = "./daily_logs"
    process_logs(input_files, output_dir)
    print(f"Daily log files created in '{output_dir}'")