
# Parallel Result Processing for Examination Branch

## 1. Project Overview

This project implements serial and parallel processing of student examination results.

It processes student marks and generates:
- Student GPA
- Class-wise student rankings
- Course-wise grade distribution

## 2. System Information

- Processor: Intel Core i7-7600U @ 2.80 GHz
- Physical cores: 2
- Logical CPUs: 4
- Operating system: Ubuntu on WSL
- Python version: 3.14.4
- Dataset records: 600,000
- Total students: 120,000

## 3. Project Files

- generator.py: Generates the examination dataset.
- serial.py: Processes results using serial execution.
- parallel.py: Processes results using multiprocessing.
- memory_test.py: Measures combined memory usage.
- input.csv: Generated input dataset (not included in submission).
- gpa.csv: Student GPA results.
- ranks.csv: Class-wise rankings.
- distribution.csv: Course-wise grade distribution.

## 4. How to Run

Generate the dataset:

    python3 generator.py

Run serial processing:

    python3 serial.py

Run parallel processing:

    python3 parallel.py --workers 1

    python3 parallel.py --workers 2

    python3 parallel.py --workers 4

    python3 parallel.py --workers 8

Measure memory usage:

    python3 memory_test.py

## 5. Performance Results

Each configuration was executed five times. Median processing times:

| Configuration | Median Time (seconds) |
|---|---:|
| Serial | 3.2587 |
| 1 Worker | 6.2879 |
| 2 Workers | 4.3257 |
| 4 Workers | 5.0562 |
| 8 Workers | 3.9517 |

## 6. Memory Usage

Peak combined memory usage with 4 workers:

- 546.17 MB
- 0.533 GB

The measured memory usage was below the 1 GB limit.

## 7. Correctness Verification

The serial and parallel output files were compared using the Linux diff command.

All three output files were identical:
- gpa.csv
- ranks.csv
- distribution.csv

## 8. Performance Observation

The parallel implementation did not outperform the serial implementation on this laptop.

Multiprocessing introduces overhead from process creation, data distribution, communication and result combination. The laptop has two physical cores, which also limits the benefit of using additional workers.

The 8-worker configuration was the fastest among the tested parallel configurations, but serial processing remained faster.
