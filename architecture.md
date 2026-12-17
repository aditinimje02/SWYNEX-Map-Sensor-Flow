
# Sensor Flow Architecture

## Simulated Energy Monitoring System

```mermaid
flowchart TD
    A[Simulated Sensor Data] --> B[Input: practice-data.csv]
    B --> C[Python: sensor_flow.py]
    C --> D[Validate Columns and Records]
    D --> E[Check Timestamp Format]
    E --> F[Save Validation Results]
    F --> G[Output: validation-results.csv]
    G --> H[User Views CSV Results]
```

## Flow Explanation

1. Simulated sensor readings are provided through practice-data.csv.
2. Python reads the CSV input.
3. Required columns and sensor records are checked.
4. Timestamp format is validated.
5. Test results are saved in validation-results.csv.
6. The user can view the results locally.

## Assumptions and Limitations

- The input data is simulated.
- No physical sensors or live hardware are connected.
- No cloud storage or live dashboard is implemented.
- The project runs locally using Python.
