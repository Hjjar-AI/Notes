---
title: Bash Scripting Guide
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:35Z
---

# Bash Scripting Guide

## Contents

- [Part 1: Understanding the Fundamentals](#note-section-1)
- [Part 2: Getting Started](#note-section-2)
- [Part 3: Navigating the Filesystem](#note-section-3)
- [Part 4: Variables](#note-section-4)
- [Part 5: Functions](#note-section-5)
- [Part 6: Input, Output, and Error Redirection](#note-section-6)
- [Part 7: Comparisons](#note-section-7)
- [Part 8: Conditional Statements](#note-section-8)
- [Part 9: Positional Parameters](#note-section-9)
- [Part 10: Loops](#note-section-10)
- [Part 11: Arithmetic Operations](#note-section-11)
- [Part 12: Arrays](#note-section-12)
- [Part 13: Best Practices](#note-section-13)
- [Part 14: Advanced Techniques](#note-section-14)
- [Part 15: Real-World Examples](#note-section-15)
- [Part 16: Testing and Debugging](#note-section-16)
- [Part 17: Cron and Scheduling](#note-section-17)
- [Part 18: Common Pitfalls and Solutions](#note-section-18)
- [Conclusion](#note-section-19)


Based on the comprehensive tutorial from LinuxConfig.org and supplemented with modern best practices, this guide will take you from absolute beginner to confident Bash script writer.

---

<a id="note-section-1"></a>

## Part 1: Understanding the Fundamentals

### What is Bash?

**Bash** (Bourne-Again SHell) is a command language interpreter and the default shell on most GNU/Linux systems. It's a macro processor that allows for both interactive and non-interactive command execution.

**Shell** is the program that interprets your commands and interacts with the operating system. When you open a terminal window, you're interacting with a shell.

**Scripting** is the process of automating command execution—writing a series of commands in a file that can be executed together, rather than typing them one by one.

### Why Learn Bash Scripting?

Bash scripting is an essential skill for:
- System administration
- DevOps and automation
- Data processing
- Task scheduling and cron jobs
- Managing server infrastructure

---

<a id="note-section-2"></a>

## Part 2: Getting Started

### Your First Script

**Step 1: Create a script file**

```bash
$ touch hello-world.sh
```

**Step 2: Add the shebang and commands**

```bash
#!/bin/bash

echo "Hello World"
```

The shebang (`#!`) tells the system which interpreter to use.

**Step 3: Make it executable**

```bash
$ chmod +x hello-world.sh
```

**Step 4: Run it**

```bash
$ ./hello-world.sh
Hello World
```

### Alternative Execution Methods

You can also execute a script without making it executable by calling Bash explicitly:

```bash
$ bash hello-world.sh
```

Or by sourcing it (runs in the current shell context):

```bash
$ source hello-world.sh
```

### File Extensions and Permissions

On Linux, file extensions are mostly for human readability—the `file` command determines the actual type:

```bash
$ file hello-world.sh
hello-world.sh: Bourne-Again shell script, ASCII text executable
```

---

<a id="note-section-3"></a>

## Part 3: Navigating the Filesystem

### Relative vs Absolute Paths

**Absolute paths** start from the root directory (`/`):

```bash
$ cd /home/username/Documents
```

**Relative paths** start from your current location:

```bash
$ cd Documents          # If you're already in /home/username
$ cd ../                 # Move up one directory
```

### Essential Navigation Commands

| Command | Purpose |
|---------|---------|
| `pwd` | Print current working directory |
| `cd` | Change directory (with no args goes to home) |
| `cd -` | Toggle between last two locations |
| `cd ~` | Go to home directory |
| `ls` | List directory contents |

---

<a id="note-section-4"></a>

## Part 4: Variables

### Declaring and Using Variables

```bash
#!/bin/bash

# Simple variable assignment (no spaces around =)
greeting="Welcome"

# Command substitution (store command output)
user=$(whoami)
day=$(date +%A)

# Using variables (prefix with $)
echo "$greeting back $user! Today is $day."
```

### Important Rules

1. **No spaces** around the `=` sign
2. **Uppercase names** are reserved for system variables—use lowercase for your own variables
3. **Quote your variables** to prevent word splitting
4. Use **curly braces** `${var}` when the variable is followed by characters that could be part of the name

### Arithmetic with Variables

```bash
a=4
b=8
echo $[$a + $b]    # 12
```

### Internal Variables

Bash provides many built-in variables:

| Variable | Purpose |
|----------|---------|
| `$BASH_VERSION` | Bash version |
| `$HOME` | User's home directory |
| `$USER` | Current username |
| `$PATH` | Command search path |
| `$PWD` | Current directory |
| `$RANDOM` | Random number |

---

<a id="note-section-5"></a>

## Part 5: Functions

Functions group commands into reusable blocks:

```bash
#!/bin/bash

# Function definition
function user_details {
    echo "User Name: $(whoami)"
    echo "Home Directory: $HOME"
}

# Function call
user_details
user_details  # Call again
```

### Function Best Practices

- Define functions **before** calling them
- Use **indentation** for readability
- Keep functions **focused** on a single task
- Use **descriptive names**

### Functions with Arguments

```bash
#!/bin/bash

function greet {
    echo "Hello, $1!"  # $1 is the first argument
}

greet "Alice"  # Output: Hello, Alice!
```

---

<a id="note-section-6"></a>

## Part 6: Input, Output, and Error Redirection

### Standard Streams

Every command has three standard streams:

| Stream | Descriptor | Purpose |
|--------|------------|---------|
| stdin | 0 | Standard input (keyboard by default) |
| stdout | 1 | Standard output (terminal by default) |
| stderr | 2 | Standard error (terminal by default) |

### Redirection Operators

| Operator | Purpose |
|----------|---------|
| `>` | Redirect stdout to a file (overwrite) |
| `>>` | Redirect stdout to a file (append) |
| `2>` | Redirect stderr to a file |
| `&>` | Redirect both stdout and stderr |
| `<` | Read input from a file |
| `2>&1` | Redirect stderr to stdout |

### Examples

```bash
# Redirect stdout to a file
$ ls > files.txt

# Redirect stderr to a file
$ ls nonexistent 2> error.txt

# Redirect both to the same file
$ ls nonexistent &> output.txt

# Discard output (send to /dev/null)
$ command 2> /dev/null

# Read input from a file
$ cat < input.txt
```

---

<a id="note-section-7"></a>

## Part 7: Comparisons

### Numeric Comparisons

| Operator | Meaning |
|----------|---------|
| `-eq` | Equal to |
| `-ne` | Not equal to |
| `-lt` | Less than |
| `-gt` | Greater than |
| `-le` | Less than or equal |
| `-ge` | Greater than or equal |

```bash
[ 100 -eq 50 ]; echo $?   # 1 (false)
[ 100 -gt 50 ]; echo $?   # 0 (true)
```

### String Comparisons

| Operator | Meaning |
|----------|---------|
| `=` | Equal to |
| `!=` | Not equal to |
| `-z` | String is empty |
| `-n` | String is not empty |

```bash
[ "GNU" = "UNIX" ]; echo $?   # 1 (false)
[ -z "" ]; echo $?            # 0 (true, empty)
```

### File Tests

| Operator | Meaning |
|----------|---------|
| `-d` | Directory exists |
| `-f` | File exists |
| `-e` | File/directory exists |
| `-r` | File is readable |
| `-w` | File is writable |
| `-x` | File is executable |

---

<a id="note-section-8"></a>

## Part 8: Conditional Statements

### If/Then/Else

```bash
#!/bin/bash

num_a=100
num_b=200

if [ $num_a -lt $num_b ]; then
    echo "$num_a is less than $num_b!"
else
    echo "$num_a is not less than $num_b!"
fi
```

### If/Elif/Else

```bash
#!/bin/bash

if [ $num_a -lt $num_b ]; then
    echo "Less than"
elif [ $num_a -gt $num_b ]; then
    echo "Greater than"
else
    echo "Equal to"
fi
```

### Using `[[ ]]` (Bash-specific, more powerful)

```bash
# [[ ]] supports pattern matching and regex
if [[ $name == "admin" ]]; then
    echo "Welcome admin"
fi

if [[ $filename == *.txt ]]; then
    echo "Text file detected"
fi
```

---

<a id="note-section-9"></a>

## Part 9: Positional Parameters

Access command-line arguments inside your script:

```bash
#!/bin/bash

echo "First argument: $1"
echo "Second argument: $2"
echo "All arguments: $*"
echo "Number of arguments: $#"
```

### Special Variables

| Variable | Purpose |
|----------|---------|
| `$0` | Script name |
| `$1`-`$9` | Positional arguments |
| `$#` | Number of arguments |
| `$*` | All arguments as a single string |
| `$@` | All arguments as separate strings |
| `$?` | Exit status of last command |
| `$$` | Process ID of the script |

### Example: Backup Script with Arguments

```bash
#!/bin/bash

if [ -z $1 ]; then
    user=$(whoami)
else
    if [ ! -d "/home/$1" ]; then
        echo "User home directory doesn't exist."
        exit 1
    fi
    user=$1
fi

echo "Backing up user: $user"
```

---

<a id="note-section-10"></a>

## Part 10: Loops

### For Loop

Iterate through a list of items:

```bash
#!/bin/bash

# Basic for loop
for i in 1 2 3; do
    echo $i
done

# Loop through command output
for file in $(ls); do
    echo "File: $file"
done

# Loop through a range
for i in {1..10}; do
    echo $i
done

# C-style for loop
for ((i=0; i<5; i++)); do
    echo $i
done
```

### While Loop

Execute while a condition is true:

```bash
#!/bin/bash

counter=0
while [ $counter -lt 3 ]; do
    let counter+=1
    echo $counter
done

# Infinite loop with break
while true; do
    read -p "Enter 'quit' to exit: " input
    if [ "$input" = "quit" ]; then
        break
    fi
    echo "You entered: $input"
done
```

### Until Loop

Execute until a condition becomes true (opposite of while):

```bash
#!/bin/bash

counter=6
until [ $counter -lt 3 ]; do
    let counter-=1
    echo $counter
done
# Output: 5, 4, 3, 2
```

### Loop Control

| Command | Purpose |
|---------|---------|
| `break` | Exit the loop entirely |
| `continue` | Skip to the next iteration |

---

<a id="note-section-11"></a>

## Part 11: Arithmetic Operations

### Arithmetic Expansion (Recommended)

```bash
# Basic operations
echo $(( 12 + 5 ))    # 17
echo $(( 100 - 1 ))   # 99
echo $(( 3 * 11 ))    # 33
echo $(( 100 / 10 ))  # 10
echo $(( 99 % 10 ))   # 9 (modulus)

# With variables
x=10; y=33
z=$(( $x * $y ))
echo $z               # 330
```

### Using `expr`

```bash
expr 2 + 2      # 4
expr 6 \* 6     # 36 (escape *)
expr 1000 - 999 # 1
```

### Using `let`

```bash
let a=2+2
echo $a          # 4
let "b=4*($a-1)"
echo $b          # 12
let c++
echo $c          # Increment
```

### Using `bc` for Floating Point

Bash only handles integers natively—use `bc` for decimals:

```bash
echo 'scale=2; 8.5 / 2.3' | bc    # 3.69
echo 'scale=30; 8.5 / 2.3' | bc   # 3.695652173913043478260869565217
echo 'scale=50; sqrt(50)' | bc    # 7.07106781186547524400844362104849039284835937688474
```

---

<a id="note-section-12"></a>

## Part 12: Arrays

### Indexed Arrays

```bash
#!/bin/bash

# Declare an array
fruits=("apple" "banana" "cherry")

# Access elements
echo ${fruits[0]}    # apple
echo ${fruits[1]}    # banana

# All elements
echo ${fruits[@]}    # apple banana cherry

# Array length
echo ${#fruits[@]}   # 3

# Add element
fruits+=("date")

# Loop through array
for fruit in "${fruits[@]}"; do
    echo $fruit
done
```

### Associative Arrays (Bash 4+)

```bash
#!/bin/bash

# Declare associative array
declare -A user

# Assign values
user[name]="Alice"
user[age]="30"
user[city]="New York"

# Access values
echo "${user[name]}"    # Alice

# Loop through keys
for key in "${!user[@]}"; do
    echo "$key: ${user[$key]}"
done
```

---

<a id="note-section-13"></a>

## Part 13: Best Practices

### 1. Start Every Script with Strict Mode

```bash
#!/bin/bash
set -Eeuo pipefail
```

What each option does:

| Option | Purpose |
|--------|---------|
| `set -e` | Exit immediately if any command fails |
| `set -u` | Treat unset variables as errors |
| `set -o pipefail` | A pipeline fails if any command in it fails |
| `set -E` | Trap errors in functions |

### 2. Always Quote Your Variables

```bash
# BAD - can break with spaces or special characters
file=$1
rm $file

# GOOD
file="$1"
rm "$file"

# BAD - empty variable becomes [ -n ] which is always true
if [ -n $var ]; then echo "set"; fi

# GOOD
if [ -n "$var" ]; then echo "set"; fi
```

### 3. Use `[[ ]]` Over `[ ]` in Bash

```bash
# POSIX (portable, but limited)
if [ "$name" = "admin" ]; then echo "ok"; fi

# Bash (more features, safer)
if [[ $name == "admin" ]]; then echo "ok"; fi
```

### 4. Use `$()` Over Backticks

```bash
# BAD - backticks (deprecated, harder to nest)
files=`ls`

# GOOD - $() (modern, nestable)
files=$(ls)
```

### 5. Use `mktemp` for Temporary Files

```bash
temp_file=$(mktemp)
trap 'rm -f "$temp_file"' EXIT
```

### 6. Add Comments and Use Functions

```bash
# This function validates user input
function validate_input {
    local input="$1"
    # ... validation logic ...
}
```

### 7. Use Meaningful Variable Names

```bash
# BAD
x="/var/log/app.log"

# GOOD
log_file_path="/var/log/app.log"
```

### 8. Handle Errors Properly

```bash
#!/bin/bash
set -euo pipefail

# Trap errors for cleanup
trap 'echo "Error on line $LINENO"; exit 1' ERR

# Check command success
if ! command; then
    echo "Command failed" >&2
    exit 1
fi
```

### 9. Use ShellCheck for Linting

```bash
$ shellcheck myscript.sh
```

---

<a id="note-section-14"></a>

## Part 14: Advanced Techniques

### Debugging with `set -x`

```bash
#!/bin/bash
set -x  # Print each command before execution

# Your script here

set +x  # Turn off debugging
```

### Using `trap` for Cleanup

```bash
#!/bin/bash
set -euo pipefail

# Cleanup function
cleanup() {
    echo "Cleaning up..."
    rm -f /tmp/tempfile_*
}

# Trap on script exit, interrupt, and termination
trap cleanup EXIT INT TERM

# Script logic here
```

### Process Substitution

```bash
# Compare two command outputs without temporary files
diff <(ls dir1) <(ls dir2)
```

### Using `read` for User Input

```bash
read -p "Enter your name: " name
echo "Hello, $name!"
```

### Here Documents

```bash
cat << EOF
This is a multi-line
string that can contain
variables like $HOME
EOF
```

### Regular Expressions with `=~`

```bash
if [[ $email =~ ^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$ ]]; then
    echo "Valid email"
fi
```

---

<a id="note-section-15"></a>

## Part 15: Real-World Examples

### Backup Script (From the Tutorial)

```bash
#!/bin/bash
set -euo pipefail

# This script backs up a user's home directory to /tmp/
user=$(whoami)
input="/home/$user"
output="/tmp/${user}_home_$(date +%Y-%m-%d_%H%M%S).tar.gz"

function total_files {
    find "$1" -type f | wc -l
}

function total_directories {
    find "$1" -type d | wc -l
}

tar -czf "$output" "$input" 2> /dev/null

src_files=$(total_files "$input")
src_directories=$(total_directories "$input")

echo "Files to be included: $src_files"
echo "Directories to be included: $src_directories"

if [ $src_files -eq $arch_files ]; then
    echo "Backup completed! Details:"
    ls -l "$output"
else
    echo "Backup failed!"
    exit 1
fi
```

### System Information Script

```bash
#!/bin/bash
set -euo pipefail

echo "=== System Information ==="
echo "Hostname: $(hostname)"
echo "OS: $(uname -a)"
echo "Uptime: $(uptime -p)"
echo "Memory: $(free -h | grep Mem | awk '{print $3 "/" $2}')"
echo "Disk: $(df -h / | awk 'NR==2 {print $3 "/" $2 " (" $5 ")"}')"
echo "Users: $(who | wc -l) logged in"
```

### Log Rotator

```bash
#!/bin/bash
set -euo pipefail

LOG_DIR="/var/log/myapp"
MAX_FILES=5

rotate_logs() {
    local log_file="$1"
    
    if [ ! -f "$log_file" ]; then
        echo "Log file not found: $log_file"
        return 1
    fi
    
    # Remove oldest if exists
    if [ -f "${log_file}.${MAX_FILES}" ]; then
        rm "${log_file}.${MAX_FILES}"
    fi
    
    # Rotate files
    for i in $(seq $((MAX_FILES-1)) -1 1); do
        if [ -f "${log_file}.$i" ]; then
            mv "${log_file}.$i" "${log_file}.$((i+1))"
        fi
    done
    
    mv "$log_file" "${log_file}.1"
    touch "$log_file"
}

rotate_logs "${LOG_DIR}/app.log"
echo "Log rotation completed"
```

---

<a id="note-section-16"></a>

## Part 16: Testing and Debugging

### Using `bash -n` for Syntax Checking

```bash
$ bash -n myscript.sh   # Check syntax without executing
```

### Using `bash -x` for Tracing

```bash
$ bash -x myscript.sh   # Run with debug output
```

### Adding Logging

```bash
#!/bin/bash

LOG_FILE="/var/log/myscript.log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$LOG_FILE"
}

log "Script started"
# ... script logic ...
log "Script completed"
```

### Exit Codes

```bash
#!/bin/bash

# Successful execution
exit 0

# Error conditions
exit 1   # General error
exit 2   # Misuse of shell builtins
exit 126 # Command invoked cannot execute
exit 127 # Command not found
```

---

<a id="note-section-17"></a>

## Part 17: Cron and Scheduling

### Basic Cron Syntax

```bash
# ┌───────────── minute (0 - 59)
# │ ┌───────────── hour (0 - 23)
# │ │ ┌───────────── day of month (1 - 31)
# │ │ │ ┌───────────── month (1 - 12)
# │ │ │ │ ┌───────────── day of week (0 - 6, Sunday=0)
# │ │ │ │ │
# * * * * * command_to_execute
```

### Examples

```bash
# Run daily at 2:30 AM
30 2 * * * /home/user/backup.sh

# Run every hour
0 * * * * /home/user/script.sh

# Run every 5 minutes
*/5 * * * * /home/user/check.sh

# Run at reboot
@reboot /home/user/startup.sh
```

### Managing Cron Jobs

```bash
$ crontab -l          # List current jobs
$ crontab -e          # Edit jobs
$ crontab -r          # Remove all jobs
```

---

<a id="note-section-18"></a>

## Part 18: Common Pitfalls and Solutions

### Pitfall 1: Unquoted Variables

```bash
# Problem
file="my documents"
rm $file    # Tries to remove "my" and "documents"

# Solution
rm "$file"  # Removes "my documents"
```

### Pitfall 2: Using `>` Instead of `>>`

```bash
# Problem - overwrites file
echo "First line" > log.txt
echo "Second line" > log.txt   # Overwrites!

# Solution - append
echo "First line" >> log.txt
echo "Second line" >> log.txt  # Appends
```

### Pitfall 3: Forgetting `set -e`

```bash
# Problem - script continues after failure
cp important.txt /backup/
rm important.txt   # Runs even if copy failed

# Solution
set -e
cp important.txt /backup/
rm important.txt   # Only runs if cp succeeded
```

### Pitfall 4: Using `ls` in Loops

```bash
# Problem - breaks with spaces in filenames
for file in $(ls); do
    echo $file
done

# Solution - use glob
for file in *; do
    echo "$file"
done
```

---

<a id="note-section-19"></a>

## Conclusion

Bash scripting is a powerful skill that enables you to automate tasks, manage systems, and build tools efficiently. This guide has covered:

1. **Fundamentals**: What Bash is and how to get started
2. **Core Concepts**: Variables, functions, and redirections
3. **Control Flow**: Conditionals and loops
4. **Advanced Topics**: Arrays, arithmetic, and best practices
5. **Real-World Applications**: Backup scripts and system monitoring
6. **Professional Practices**: Testing, debugging, and scheduling

### Next Steps

- Practice writing scripts for your daily tasks
- Use `shellcheck` to improve script quality
- Read the [GNU Bash Reference Manual](https://www.gnu.org/software/bash/manual/)
- Explore advanced topics like `awk`, `sed`, and regular expressions
- Learn about testing frameworks like BATS

### Additional Resources

- **Books**: "Linux Command Line and Shell Scripting Bible"
- **Online**: LinuxConfig.org, Linux Handbook
- **Community**: Stack Overflow, Reddit r/bash, Linux forums

*"The only way to learn a new programming language is by writing programs in it."* — Dennis Ritchie
