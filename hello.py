# RK CYBER LAB
# Project 01: System Information Tool

import platform
import socket
from datetime import datetime
import sys

print("=" * 40)
print("       RK CYBER LAB")
print("   SYSTEM INFORMATION TOOL")
print("=" * 40)

print("Computer Name:", socket.gethostname())
print("Operating System:", platform.system())
print("OS Version:", platform.version())
print("Machine Type:", platform.machine())
print("Python Version:", sys.version.split()[0])
print("Current Date & Time:", datetime.now())

print("=" * 40)
print("       PROJECT COMPLETED")
print("=" * 40)
