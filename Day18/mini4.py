def filter_log_entries(filename):
    with open(filename, "r") as file:
        for line in file:
            # Return only ERROR or WARNING log lines
            if "ERROR" in line or "WARNING" in line:
                yield line.strip()


# ----------- Create a sample log file for testing -----------
with open("application.log", "w") as f:
    f.write("INFO: Server started\n")
    f.write("WARNING: CPU temperature high\n")
    f.write("ERROR: Unable to load configuration file\n")
    f.write("INFO: User logged in\n")
    f.write("ERROR: Database unreachable\n")
    f.write("DEBUG: Session token generated\n")


# ----------- Using the log parser generator -----------
for log in filter_log_entries("application.log"):
    print(log)
