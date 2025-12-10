import time

logfile = "/var/log/syslog"
with open(logfile) as f:
    f.seek(0,2)
    while True:
        line = f.readline()
        if line:
            if "failed login" in line.lower():
                print("Alert:", line.strip())
        time.sleep(1)
