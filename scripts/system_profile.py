import os
import sys
import platform
import psutil

print('='*45)
print("LAPTOP CONFIGURATIONS")
print("="*45)


# Platform information
print("\n-----platform informations---- ")
print("system",platform.system())
print("computer name",platform.node())
print("OS Release:", platform.release())
print("OS Version:", platform.version())
print("Processor:", platform.processor())
print("Architecture:", platform.architecture())
print("Machine:", platform.machine())

# Python information
print("\n--- PYTHON INFORMATION ---")
print("Python Version:", sys.version)
print("Python Executable:", sys.executable)
print("Python Platform:", sys.platform)
print("Byte Order:", sys.byteorder)

# OS information
print("\n--- OS INFORMATION ---")
print("OS Name:", os.name)
print("CPU Cores:", os.cpu_count())
print("Current Directory:", os.getcwd())
print("Home Directory:", os.path.expanduser("~"))

print("\n" + "=" * 45)
print("       INFORMATION COLLECTION COMPLETE")
print("=" * 45)


# RAM information
ram = psutil.virtual_memory()

print("Total RAM:", round(ram.total / (1024**3), 2), "GB")
print("Available RAM:", round(ram.available / (1024**3), 2), "GB")
print("RAM Usage:", ram.percent, "%")

# Disk information
disk = psutil.disk_usage("C:\\")

print("Total Disk:", round(disk.total / (1024**3), 2), "GB")
print("Free Disk:", round(disk.free / (1024**3), 2), "GB")

# CPU information
print("CPU Cores:", psutil.cpu_count())
print("CPU Usage:", psutil.cpu_percent(interval=1), "%")