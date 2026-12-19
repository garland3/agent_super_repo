# AFL-GCC Demo

This repository demonstrates how to use `afl-gcc` with a sample vulnerable program.

## Prerequisites
- Docker installed.
- Visual Studio Code (optional, for using VSCode tasks)

## Setup

### Using VSCode Tasks
If you're using Visual Studio Code, you can use the provided tasks:
1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on macOS)
2. Type "Tasks: Run Task"
3. Select "Docker Run Interactive"

This will automatically build the Docker image and run it in interactive mode.

### Manual Setup
1. Build the Docker container:
   ```sh
   docker build -t afl-gcc-demo .
   ```
   - `-t afl-gcc-demo`: Tags the container image with the name "afl-gcc-demo"
   - `.`: Uses the Dockerfile in the current directory

2. Run the container:
   ```sh
   docker run -it --rm -v $(pwd):/app afl-gcc-demo
   ```
   - `-it`: Runs the container interactively with a terminal
   - `--rm`: Automatically removes the container when it exits
   - `-v $(pwd):/app`: Mounts the current directory to /app in the container
   - `afl-gcc-demo`: The name of the container image to run

## Compile and Fuzz
1. Compile the target program using `afl-gcc`:
   ```sh
   make
   ```
   This uses afl-gcc with the following flags:
   - `-g`: Adds debugging information
   - `-O2`: Enables level 2 optimization

2. Start fuzzing with AFL++:
   ```sh
   afl-fuzz -i inputs -o outputs ./vuln @@
   ```
   Command arguments explained:
   - `-i inputs`: Specifies the directory containing initial test cases
   - `-o outputs`: Specifies where AFL++ will store its findings
   - `./vuln`: The target binary to fuzz
   - `@@`: A placeholder that AFL++ replaces with input filenames during fuzzing

## Directory Structure
- `inputs/`: Contains initial test cases for AFL++ to start fuzzing
- `outputs/`: Created by AFL++ to store:
  - `crashes/`: Test cases that caused the program to crash
  - `queue/`: Test cases that triggered new program behaviors
  - `hangs/`: Test cases that caused the program to hang
- `.vscode/`: Contains VSCode configuration
  - `tasks.json`: Defines tasks for building and running the Docker container

## Notes
- Add sample inputs to the `inputs/` directory before starting the fuzzer
- Monitor the `outputs/crashes` directory for any vulnerabilities found
- AFL++ will show a status screen during fuzzing with metrics like execution speed, coverage, and crashes found
- The Docker container is pre-configured with the necessary core pattern settings for AFL++
