import os
import sys

def check_health:
 # Check if the dependencies are installed
 if not os.path.exists('requirements.txt'):
 print('Error: requirements.txt not found')
 sys.exit(1)
 # Check if the coding agent is configured
 if not os.path.exists('config.json'):
 print('Error: config.json not found')
 sys.exit(1)

if __name__ == '__main__':
 check_health