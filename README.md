# Dockerized Python Data Processing

## Project Overview

This project demonstrates how to containerize a Python script using Docker. The application reads employee information from a CSV file and processes the data using the Pandas library.

Docker is used to package the Python application and its dependencies into a portable container.

## Technologies Used

- Linux
- Python
- Pandas
- Docker
- Git
- GitHub

## Project Structure

```text
dockerized-python-script/
├── data/
│   └── data.csv
├── process_data.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## Implementation Steps

### 1. Build Docker Image

```bash
docker build -t python-data-processor:v1 .
```

### 2. Run Python Application

```bash
docker run --rm -v "$(pwd)/data:/app/data" python-data-processor:v1
```

### 3. Verify Docker Image

```bash
docker images
```

### 4. Verify Application Output

The application displays:

- Employee dataset
- Statistical summary
- Average salary
- Department-wise employee count

## Docker Configuration

The application uses the official Python 3.12 slim image.

Pandas is installed through requirements.txt.

## Docker Volume

A volume is mounted to connect the local CSV directory with the container.

```bash
-v "$(pwd)/data:/app/data"
```

This allows the application to process updated CSV files without rebuilding the Docker image.

## Learning Outcomes

- Understanding Python application containerization.
- Managing Python dependencies using requirements.txt.
- Creating and building Docker images.
- Running Python scripts inside containers.
- Using Docker volumes for external data.
- Processing CSV files using Pandas.

## Author

DevOps sayed👍😎
