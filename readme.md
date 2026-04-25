# 📊 Big Data Project: Student Performance Analysis (Group_I)

## 📌 Overview

This project focuses on analyzing student performance data using the Hadoop ecosystem. The objective is to process and extract meaningful insights from educational data such as marks, attendance, study hours, and grades.

The project demonstrates a complete Big Data pipeline using HDFS for storage, MapReduce for processing, and Hive for analytical querying.

---

## 🎯 Objectives

* Analyze student performance based on marks
* Calculate average performance based on study hours and attendance
* Identify pass/fail trends using grade distribution

---

## 🏗️ Architecture

Raw Dataset → HDFS → MapReduce Processing → Processed Output → Hive Tables → Analytical Queries → Insights

---

## 🔄 Data Flow

1. Dataset is uploaded to HDFS
2. MapReduce jobs process raw data
3. Output is stored back in HDFS
4. Hive tables are created on processed data
5. Queries are executed to generate insights

---

## 🛠️ Tools Used

* Hadoop (HDFS, MapReduce)
* Hive
* Cloudera (Quickstart VM)

---

## 💻 Technologies

* Python (Hadoop Streaming for MapReduce)
* Linux (Command Line Interface)

---

## ⚙️ Implementation Steps

### 1. HDFS

* Created directories for input and output
* Uploaded dataset into HDFS
* Verified data storage

### 2. MapReduce

* Implemented Mapper and Reducer using Python
* Performed data transformation and aggregation
* Generated processed output (e.g., grade-wise counts, averages)

### 3. Hive

* Created Hive tables on processed data
* Loaded data from HDFS
* Executed queries using:

  * GROUP BY
  * ORDER BY
* Extracted insights such as:

  * Grade distribution
  * Performance trends

---

## 🤖 Use of Generative AI

Generative AI tools were used for:

* Writing MapReduce logic
* Debugging errors
* Generating Hive queries
* Improving overall implementation

---

## 📊 Results & Insights

* Identified distribution of students across grades
* Observed relationship between study hours and performance
* Analyzed pass/fail trends
* Derived meaningful insights from educational data

---

## 📚 Learning Outcomes

* Understanding of Hadoop ecosystem
* Hands-on experience with HDFS, MapReduce, and Hive
* Ability to process large datasets
* Effective use of AI tools in development

---

## ⚠️ Notes

* All code used in the project is understood and tested
* The project follows a complete Big Data pipeline
* Suitable for academic evaluation and demonstration

---
