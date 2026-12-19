# 🌿 **Air Quality Detector – City-Based AQI Monitoring using Python**

## 📌 **Project Description**

Air Quality Detector is a Python-based desktop application developed using Python and Tkinter GUI. This project allows users to check the Air Quality Index (AQI) of different cities through a simple and user-friendly graphical interface.

Users can select a city from the dropdown list and click the **CHECK AIR QUALITY** button to view its AQI value and corresponding air quality category.

The application fetches air quality information using the Open-Meteo Air Quality API and displays the results with color-coded categories for easy understanding.

## 🚀 **Features**

- Graphical user interface using Tkinter.
- Select different cities from a dropdown menu.
- Fetch current AQI information using the Open-Meteo API.
- Display Air Quality Index (AQI) values.
- Show air quality categories based on AQI levels.
- Color-coded results for easy identification.
- Simple and user-friendly interface.
- Error handling for API and network issues.
- Supports multiple cities in India.

## 🛠️ **Technologies Used**

- Python 3
- Tkinter
- Requests Library
- Open-Meteo Air Quality API
- JSON
- GUI Development

## 💻 **Requirements**

- Python 3.x
- Tkinter GUI Library
- Requests Library
- VS Code or any Python IDE
- Internet Connection

##  **Application Controls**

| Control | Action |
| ------- | ------ |
| City Dropdown | Select your preferred city |
| Check Air Quality | Fetch and display AQI information |

## 🧠 **Working Process**

The Air Quality Detector works through the following steps:

1. The user selects a city from the dropdown menu.
2. The application retrieves the latitude and longitude of the selected city.
3. It sends a request to the Open-Meteo Air Quality API.
4. The API returns the available air quality information.
5. The application extracts the AQI value.
6. The AQI value is classified into an air quality category.
7. The result is displayed on the screen with a corresponding color.

## 📊 **AQI Categories**

| AQI Range | Air Quality Category |
| --------- | -------------------- |
| 0–50 | Good |
| 51–100 | Moderate |
| 101–150 | Unhealthy for Sensitive Groups |
| 151–200 | Unhealthy |
| 201–300 | Very Unhealthy |
| 301+ | Hazardous |

## 🌍 **Supported Cities**

1. Tirupati
2. Kadapa
3. Hyderabad
4. Chennai
5. Bengaluru
6. Vijayawada
7. Visakhapatnam
8. Mumbai
9. Delhi

## 🔗 **API Used**

**Open-Meteo Air Quality API**

The API provides air quality information based on geographical coordinates. This project uses the US AQI value.

## 🎯 **Learning Outcomes**

- Understanding Python GUI Development.
- Working with APIs.
- Sending HTTP requests using the Requests library.
- Handling JSON responses.
- Understanding Air Quality Index (AQI).
- Implementing conditional statements.
- Using Python dictionaries.
- Exception Handling.
- Building real-time data-based applications.

## 👩‍💻 **Author**

**Kolisetty Sreedevi**

B.Tech | CSE (Artificial Intelligence & Machine Learning)

---

⭐ If you like this project, don't forget to give a star to the repository!
