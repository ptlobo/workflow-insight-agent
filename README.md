# Workflow Insight Agent

## Overview

Workflow Insight Agent is a modular AI-assisted automation system that analyzes operational workflow data and generates both structured reports and AI-driven insights.

The system processes a dataset of operational tasks stored in a CSV file, performs workflow analysis using Python and Pandas, exports a structured Excel report, and generates an AI-driven operational summary using a Large Language Model (LLM).

The design follows a **modular architecture** where each component performs a single responsibility and a central controller orchestrates the workflow.

---

## Key Features

- Modular Python architecture
- Structured workflow analysis using Pandas
- Automated Excel report generation
- AI-generated operational insights using an LLM
- Prompt-driven reporting workflow
- Clear separation between deterministic logic and AI reasoning

---

## System Architecture

The Workflow Insight Agent uses **main.py** as the central workflow orchestrator.

Each module performs a specific task and returns results to `main.py`.  
The modules **do not call one another directly**.

main.py (workflow orchestrator)

Step 1 → load_data.py
Loads dataset from data/operations_tasks.csv

Step 2 → analyze_data.py
Computes workflow metrics

Step 3 → write_to_excel.py
Writes output/operations_report.xlsx

Step 4 → generate_report.py
Generates AI insight report (returns text)

Step 5 → main.py
Writes output/operations_report.md

---

## Execution Flow

The program runs the following sequence:

1. **Load dataset**
   - `load_data.py` reads the CSV dataset and returns a Pandas DataFrame.

2. **Analyze workflow data**
   - `analyze_data.py` computes operational metrics.

3. **Generate structured report**
   - `write_to_excel.py` exports the metrics to an Excel workbook.

4. **Generate AI insights**
   - `generate_report.py` uses a prompt template and LLM to generate a narrative operational report.

5. **Save AI report**
   - `main.py` saves the generated report as a Markdown document.

---

## Input Data

The workflow dataset is stored in:
data/operations_tasks.csv

The dataset contains operational tasks with attributes such as:

- task status
- team assignment
- task priority

---

## Output Files

After execution, the following outputs are generated in the `output` directory.

### Structured Excel Report
output/operations_report.xlsx

Contains:

- Total number of tasks
- Tasks by status
- Tasks by team
- High-priority open tasks

---

### AI Insight Report
output/operations_report.md

The Markdown report contains AI-generated operational insights including:

- overall workload summary
- operational bottlenecks
- team workload distribution
- potential risks
- suggested operational actions

---

## Project Structure
![img.png](img.png)

---

## Installation

Install required dependencies:

pip install -r requirements.txt

If using **LM Studio locally**, ensure the model server is running before executing the program.

---

## Running the Agent

Run the workflow using:

python main.py

The program will:

1. Load the dataset
2. Perform workflow analysis
3. Generate an Excel report
4. Produce an AI-generated operational insight report

---

## Technologies Used

- Python
- Pandas
- Pathlib
- OpenAI / LM Studio API
- Prompt Engineering
- Markdown reporting

---

## Prompt Design

The AI-generated insight report uses a structured prompt template located in:

prompts/report_prompt.txt

Separating the prompt template from the application logic allows the AI prompt to be improved without modifying the program code.

---

## Future Enhancements

Possible future improvements include:

- support for multiple workflow datasets
- automated scheduled reporting
- integration with operational databases
- dashboard visualization of workflow metrics
- multi-agent workflow analysis

---

## Author

Pallavi Lobo



