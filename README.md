# Anime Battle (Python + MySQL)

Anime Battle is a simple menu-driven Python project that uses MySQL. Two players choose anime characters and the program compares their stats to declare a winner. Every battle is stored in the database, and you can also view complete battle history.

## Features
- Compare two anime characters
- Auto-calculate winner using stats
- Save every match in MySQL
- View full battle history
- Menu-based interface

## Requirements
- Python 3.x
- MySQL installed
- Install MySQL connector:
  pip install mysql-connector-python

## Database Setup (IMPORTANT)
Before running the project, create one database and two tables in MySQL.

Database name:
anime_db

Table 1: characters
Columns:
- id — INT, PRIMARY KEY, AUTO_INCREMENT
- name — VARCHAR(100)
- anime — VARCHAR(100)
- power — INT
- speed — INT
- iq — INT
- durability — INT
- special — INT

Table 2: battle_history
Columns:
- id — INT, PRIMARY KEY, AUTO_INCREMENT
- player1 — VARCHAR(50)
- player2 — VARCHAR(50)
- char1 — VARCHAR(100)
- char2 — VARCHAR(100)
- winner — VARCHAR(100)
- p1_points — INT
- p2_points — INT
- date_time — DATETIME (auto timestamp)

 
## How to Run
1. Clone the repository:
   git clone https://github.com/YOUR_USERNAME/anime-battle.git
   cd anime-battle

2. Install required package:
   pip install mysql-connector-python

3. Create the anime_db database and both tables (see above)

4. Set your MySQL password:
   $env:DB_PASS="your_password"

5. Run the program:
   python anime.py

## Future Improvements
- Add GUI
- Add character images
- Export battle history to CSV
- Add more stats and comparisons

