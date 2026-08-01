<div align="center">
  <h1>🎬 Smart Cinema Multiplex System</h1>
  <p><i>An interactive, terminal-based theater booking system.</i></p>
  
  ![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
  ![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
</div>

<br>

## 📖 About The Project
This project is an interactive command-line application that simulates a real-world cinema booking system. It uses Object-Oriented Programming (OOP) to manage the theater environment and leverages NumPy to handle the seat matrix, track live occupancy, and calculate differential pricing across VIP and standard rows.

## ✨ Core Features
- **Live Seating Chart:** Dynamically visualizes available `[O]` and booked `[X]` seats in the terminal.
- **Interactive Booking:** Allows users to input row and seat numbers to book or cancel tickets in real-time.
- **Differential Pricing:** Uses NumPy array slicing to automatically assign higher prices to VIP back rows.
- **Instant Analytics:** Calculates total revenue and occupancy rates using vectorized matrix multiplication (`seats * prices`).
