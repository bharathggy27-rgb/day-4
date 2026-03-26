#!/usr/bin/env python3
import os
import platform
from datetime import datetime

# Current date & time
now = datetime.now()
print("---- SYSTEM INFO ----")
print(f"Date & Time: {now.strftime('%Y-%m-%d %H:%M:%S')}")

# Hostname
hostname = platform.node()
print(f"Hostname: {hostname}")

# Python version
print(f"Python Version: {platform.python_version()}")

# List files in current directory
files = os.listdir('.')
print("Files in Directory:")
for f in files:
    print(f"- {f}")

# Count number of files
print(f"Number of files: {len(files)}")

# Current user
current_user = os.getenv('USER', 'Unknown')
print(f"Current user: {current_user}")

# Accept user input
user_input = input("Enter something: ")
print(f"You entered: {user_input}")
