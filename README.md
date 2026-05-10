📶 WiFi Password Viewer

A simple, lightweight Python application featuring a graphical user interface (GUI) that retrieves and displays all saved Wi-Fi network names (SSIDs) and their corresponding passwords on your Windows machine. 


🚀 Features

*   **Automatic Retrieval:** Instantly fetches all saved Wi-Fi profiles and passwords using Windows `netsh` commands.
*   **Clean GUI:** Displays the data in a neat, easy-to-read tabular format using `tkinter` and `ttk.Treeview`.
*   **Dark Mode UI:** Aesthetic dark background (`#222`) for better visibility and a modern look.
*   **No External Libraries:** Uses Python's built-in `subprocess` and `tkinter` libraries—no `pip install` required!


🛠️ Prerequisites

Before you run the script, ensure you have the following:

1.  **Operating System:** Windows (This script relies on the Windows `netsh wlan` utility and will not work on Linux or macOS).
2.  **Python:** Python 3.x installed on your system.


💻 How to Run

1.  Clone this repository or download the Python script file.
2.  Open your terminal or command prompt.
3.  Navigate to the directory where the script is located.
4.  Run the script using the following command:

    bash
    python wifi_viewer.py
