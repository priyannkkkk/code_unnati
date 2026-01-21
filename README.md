# ✈ Flight Route Optimization and Travel Time Estimation Using Graph Theory

## 📌 Introduction
Modern air transportation networks are highly complex, involving thousands of airports and interconnected routes. Selecting an optimal route between airports is challenging due to network size and lack of transparent optimization logic in traditional systems. This project applies **graph theory** to analyze real-world flight route data and compute efficient routes with clear distance and time estimation.

---

## 🎯 Problem Statement
Flight networks are large and complex, making manual or static route analysis inefficient. Existing systems often do not clearly explain route optimization logic and fail to provide meaningful distance and travel time estimation. There is a need for a system that can compute optimized flight routes using real-world data and present results in a simple, understandable manner.

---

## 💡 Proposed Solution
- Model **airports as nodes** and **flight routes as edges**
- Apply **Dijkstra’s Algorithm** to compute the shortest route
- Estimate **total travel distance and time** using realistic modeling assumptions
- Implement the solution as a **web-based application** for easy access

---

## 🛠️ Technologies Used
- **Python 3.x** – Backend logic and graph processing  
- **Flask** – Web framework for backend API  
- **HTML, CSS, JavaScript** – Frontend interface  
- **CSV Dataset** – Real-world flight route data  
- **Dijkstra’s Algorithm** – Shortest path computation  

---

## 🧱 System Workflow / Block Diagram (Textual)
User Input  
→ Load Flight Route Dataset  
→ Graph Construction (Airports & Routes)  
→ Shortest Path Calculation (Dijkstra’s Algorithm)  
→ Distance & Time Estimation  
→ Result Display on Web Interface  

---

## ⚙️ How the System Works
1. User selects source and destination airports
2. Backend loads flight routes from CSV dataset
3. Graph is constructed using airport connections
4. Dijkstra’s Algorithm finds the shortest route
5. Distance and travel time are estimated
6. Results are displayed on the web page

---

## 📊 Results
The system successfully:
- Computes the shortest flight route between airports
- Displays the number of stops
- Estimates total travel distance (in kilometers)
- Estimates total travel time (in hours)

*(Screenshot of output can be added here)*

---

## 📂 Project Structure
