# TBB Water Project – Smart Water Sensor Selection Tool

## 1. Project Overview

This project was developed as part of the Team-Based Project (TBB) under the VIP programme at the University of Bath. The overall project focuses on developing an automated water filtration and testing system.

My contribution focuses on researching and evaluating commercially available sensors and developing a Python-based tool to support sensor selection. The tool helps compare different sensor candidates against technical and practical requirements to identify suitable components for the water monitoring system.

## 2. Project Objectives

The main objective of this tool is to simplify the process of selecting suitable commercial sensors for the water filtration and monitoring system.

It focuses on four essential sensor categories:

- **Temperature Sensors** – Monitor water temperature.
- **Turbidity Sensors** – Measure water clarity and suspended particles.
- **Conductivity Sensors** – Assess the electrical conductivity of water.
- **Pressure Sensors** – Monitor pressure within the filtration system.

## 3. Key Features

The Smart Water Sensor Selection Tool provides the following functionalities:

### Weighted Evaluation System

Each sensor candidate is evaluated using five criteria:

| Evaluation Criteria | Description |
|---|---|
| Accuracy | Measurement accuracy and reliability |
| Measurement Range | Suitability for the required operating range |
| Controller Compatibility | Compatibility with the system controller |
| Material Suitability | Suitability of materials for water contact |
| Cost | Commercial affordability |

Users can adjust the weighting of each criterion to reflect the project's priorities.

### Candidate Comparison

- Compare multiple commercial sensor candidates within each sensor category.
- Assign editable ratings from 1–5 for each evaluation criterion.
- Calculate weighted scores to support decision-making.
- Identify the most suitable candidates based on the selected priorities.

### Eligibility Verification

The tool also includes eligibility checks to help ensure that shortlisted sensors meet essential technical requirements:

- Range verified
- Accuracy verified
- Controller compatible
- Wetted material suitability verified

These checks help distinguish between sensors with high evaluation scores and sensors that satisfy the project's essential requirements.

## 4. Technologies Used

- **Python** – Main programming language.
- **Streamlit** – Development of the interactive web-based interface.

## 5. How to Run the Project

### Requirements

- Python installed on your computer.
- Streamlit.

### Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/Wing0412/TBB_water_project.git
   ```

2. Navigate to the project directory:

   ```bash
   cd TBB_water_project
   ```

3. Install Streamlit:

   ```bash
   pip install streamlit
   ```

4. Run the application:

   ```bash
   streamlit run Commercial_Sensor_Choosing.py
   ```

5. Open the local URL provided in the terminal to access the application.

## 6. Project Limitations

The sensor selection tool is designed to support preliminary component evaluation. Its results depend on the accuracy of the specifications and ratings entered by the user.

As the overall system requirements are still subject to project development, the tool provides a flexible comparison framework rather than automatically determining a universally optimal sensor.

## 7. Future Improvements

Potential improvements include:

- Integrating commercial sensor databases and automated price retrieval.
- Expanding the database of available sensor candidates.
- Improving the verification of technical specifications.
- Refining evaluation criteria based on the final system requirements.

## 8. Author

Developed as part of the University of Bath VIP Team-Based Project (TBB).

**Project:** Automated Water Filtration and Testing System  
**Contribution:** Commercial Sensor Research and Python-Based Sensor Selection Tool  
**Repository:** https://github.com/Wing0412/TBB_water_project
