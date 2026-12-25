import platform
import socket
import datetime
import os

print("=" * 45)
print("       RK CYBER SECURITY")
print("       SECURITY REPORT GENERATOR")
print("=" * 45)

computer = socket.gethostname()
system = platform.system()
version = platform.version()
processor = platform.processor()
time_now = datetime.datetime.now()

report = f"""
========================================
       RK CYBER SECURITY REPORT
========================================

Date and Time : {time_now}
Computer Name : {computer}
Operating System : {system}
OS Version : {version}
Processor : {processor}

Security Checks:
1. System information collected.
2. Local security report generated.
3. No external system scanned.

========================================
       END OF REPORT
========================================
"""

filename = "security_report.txt"

with open(filename, "w", encoding="utf-8") as file:
    file.write(report)

print("\nSecurity report generated!")
print("Report File:", os.path.abspath(filename))
print("\nReport saved successfully.")
