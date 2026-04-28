# OS Lab Assignments

This repository contains one runnable program for each OS lab assignment item.

Duplicate assignment posts for Experiment 5 and Experiment 8 are included once. Experiment 9 listed objectives instead of numbered programs, so it is mapped to five C pthread/signal programs matching those objectives.

## Layout

- `experiments/exp01_shell_utilities` - Linux shell utilities and Python mini shell
- `experiments/exp02_shell_scripting` - Shell scripting basics
- `experiments/exp03_process_management` - Process creation and management
- `experiments/exp04_cpu_scheduling` - CPU scheduling algorithms
- `experiments/exp05_multi_level_queue` - Multi-level queue scheduling
- `experiments/exp06_ipc` - Inter-process communication
- `experiments/exp07_deadlock_handling` - Banker's algorithm and deadlock handling
- `experiments/exp08_file_allocation` - File allocation strategies
- `experiments/exp09_thread_synchronization` - Thread synchronization and signals
- `experiments/exp10_memory_management` - Memory management techniques
- `scripts/os_lab_all_in_one.sh` - single-file installer generated for curl download

## Running

Python examples:

```sh
python3 experiments/exp01_shell_utilities/01_simulate_unix_commands.py
python3 experiments/exp04_cpu_scheduling/04_round_robin.py
```

Shell script examples:

```sh
bash experiments/exp02_shell_scripting/01_odd_even.sh 42
bash experiments/exp02_shell_scripting/03_fibonacci_series.sh 8
```

C pthread examples:

```sh
cc -pthread experiments/exp09_thread_synchronization/01_pthread_create_exit.c -o /tmp/thread01
/tmp/thread01
```

## Single File Curl Installer

After this repository is pushed to GitHub, download the full lab bundle with a command like:

```sh
curl -fsSL https://raw.githubusercontent.com/<owner>/<repo>/main/scripts/os_lab_all_in_one.sh -o os_lab_all_in_one.sh
bash os_lab_all_in_one.sh
```

The exact raw GitHub URL is written to `links/curl-command.txt` after the remote repository is known.
