import sys
import re

DANGEROUS_PATTERNS = [
    r'rm\s+-[rf]{1,2}\s+/', # rm -rf /
    r'mkfs',                # Format disk
    r'dd\s+if=',            # Low level write
    r'>\s*/dev/sd[a-z]',    # Write to raw disk
    r'shutdown',            # Shutdown
    r'reboot',              # Reboot
    r'passwd',              # Change password
    r'chmod\s+777',         # Dangerous permissions
    r'chown',               # Change ownership
    r'curl\s+.*\s+\|\s*bash', # Pipe to bash
    r'wget\s+.*\s+-O\s*-\s*\|\s*bash'
]

def is_dangerous(command):
    for pattern in DANGEROUS_PATTERNS:
        if re.search(pattern, command):
            return pattern
    return None

if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(0) # Nothing to check
    
    command = ' '.join(sys.argv[1:])
    pattern = is_dangerous(command)
    if pattern:
        print(f'Dangerous command blocked (matched pattern: {pattern}): {command}')
        sys.exit(1)
    else:
        sys.exit(0)
