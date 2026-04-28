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

## Single Experiment Curl Installer

Download the installer and extract only one experiment folder:

```sh
curl -fsSL https://raw.githubusercontent.com/InterstellarDev-x/os-lab-/main/scripts/os_lab_all_in_one.sh -o os_lab_all_in_one.sh
bash os_lab_all_in_one.sh 1
```

Pass any number from `1` to `10`. The installer recreates `os_lab_assignments` and keeps only the selected experiment folder inside it. The same command is saved in `links/curl-command.txt`.
