import sys
import os

print(f"Python Version: {sys.version}")
print(f"Running from: {sys.executable}")

# Check if we are actually in the virtual environment
if 'venv' in sys.executable or '.venv' in sys.executable:
    print("✅ Success: You are using the Virtual Environment!")
else:
    print("❌ Warning: You are still using the System Python.")
    