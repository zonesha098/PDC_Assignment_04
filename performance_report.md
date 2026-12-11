
# D3 – Performance Analysis Report
## Parallel Result Processing for Examination Branch

### 1. Introduction

This report evaluates the performance of serial and parallel implementations of the examination result processing system.

Both implementations were tested using the same dataset and computer.

### 2. Dataset Information

- Registration number: 235142
- Random seed: 235142
- Total records: 600,000
- Total students: 120,000
- Courses per student: 5
- Number of courses: 40

### 3. System Specifications

- Processor: Intel Core i7-7600U @ 2.80 GHz
- Physical cores: 2
- Logical CPUs: 4
- Operating system: Ubuntu on WSL
- Python version: 3.14.4

### 4. Experimental Method

Each configuration was executed five times.

The median processing time was selected for comparison.

The tested configurations were:
- Serial processing
- Parallel processing with 1 worker
- Parallel processing with 2 workers
- Parallel processing with 4 workers
- Parallel processing with 8 workers

Processing time was measured using Python's time.perf_counter().

### 5. Performance Results

| Configuration | Median Time (seconds) |
|---|---:|
| Serial | 3.2587 |
| 1 Worker | 6.2879 |
| 2 Workers | 4.3257 |
| 4 Workers | 5.0562 |
| 8 Workers | 3.9517 |

### 6. Speedup and Efficiency

Speedup = Serial Time / Parallel Time

Efficiency = Speedup / Number of Workers

| Workers | Speedup | Efficiency |
|---|---:|---:|
| 1 | 0.5182 | 51.82% |
| 2 | 0.7533 | 37.67% |
| 4 | 0.6445 | 16.11% |
| 8 | 0.8246 | 10.31% |

### 7. Performance Graphs

The following graphs were generated using Matplotlib:

- speedup_graph.png
- efficiency_graph.png

### 8. Memory Usage

Memory was measured using the psutil library.

The 4-worker configuration produced the following result:

- Peak combined memory: 546.17 MB
- Peak combined memory: 0.533 GB
- Maximum allowed memory: 1 GB

The memory usage remained within the required limit.

### 9. Correctness Verification

The output files from serial and parallel processing were compared using the Linux diff command.

The following files were identical:

- gpa.csv
- ranks.csv
- distribution.csv

This confirms that parallel processing generated the same results as serial processing.

### 10. Performance Analysis and Amdahl's Law

The serial implementation performed faster than all tested parallel configurations.

The 8-worker configuration was the fastest among the parallel configurations, but it was still slower than serial processing.

Possible reasons include:

- Process creation overhead.
- Data distribution between worker processes.
- Communication and serialization overhead.
- Combining results from different workers.
- Limited physical CPU cores.

According to Amdahl's Law, the speedup of a parallel program is limited by the portion of work that cannot be parallelized.

In this experiment, multiprocessing overhead also affected performance. Therefore, increasing the number of workers did not guarantee faster execution.

The target speedup of 2.0 with four workers was not achieved.

### 11. Profiling

The serial program was profiled using Python's cProfile.

The profiling output showed that CSV reading consumed a significant amount of cumulative execution time.

The profiling output is saved in serial_profile.txt.

### 12. Conclusion

The experiment successfully implemented and compared serial and parallel result processing.

All output files were verified to be identical, and peak measured memory usage remained below 1 GB.

However, parallel processing did not achieve a speedup over serial processing on the tested laptop.

The experiment demonstrated that multiprocessing performance depends on hardware resources, workload characteristics, and communication overhead.
