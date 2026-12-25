import platform
import socket
import getpass
import os
import sys

print("=" * 40)
print("   RK CYBER SECURITY")
print("   SYSTEM INFORMATION TOOL")
print("=" * 40)

print("Computer Name :", socket.gethostname())
print("User Name     :", getpass.getuser())
print("Operating System:", platform.system())
print("OS Version    :", platform.version())
print("Processor     :", platform.processor())
print("Python Version:", sys.version.split()[0])
print("Current Folder:", os.getcwd())

print("=" * 40)
print("System information check completed.")
print("=" * 40)
