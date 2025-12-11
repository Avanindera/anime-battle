import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
# password = "TEMP_REMOVED_FOR_GITHUB"

    database="anime_battle"
)

print("Welcome to the Ultimate Anime Battle!\nLet's see whose favorite character steals the show!")

run = 1
while run:
    print("MENU")
    print("1.Start battle\n2.View history\n3.Exit")
    ch = int(input("Enter your choice: "))

    if ch == 1:
        print("Characters list:")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM characters")
        result = cursor.fetchall()
        for row in result:
            print(row[0:3])

        player1 = input("Name of player 1: ")
        player2 = input("Name of player 2: ")
        char1 = input("PLAYER 1: ")
        char2 = input("PLAYER 2: ")

        cursor.execute("SELECT * FROM characters WHERE id = %s", (char1,))
        c1 = cursor.fetchone()

        cursor.execute("SELECT * FROM characters WHERE id = %s", (char2,))
        c2 = cursor.fetchone()

        if c1 is None or c2 is None:
            print("Invalid character ID. Try again!")
            continue

        print("\nPLAYER 1 selected:", c1[0:3])
        print("PLAYER 2 selected:", c2[0:3])

        stats = [
            ("Power", 3),
            ("Speed", 4),
            ("IQ", 5),
            ("Durability", 6),
            ("Special", 7)
        ]

        p1_points = 0
        p2_points = 0

        for stat_name, index in stats:
            s1 = c1[index]
            s2 = c2[index]

            if s1 > s2:
                print(f"{stat_name}: {s1} > {s2} → Player 1 wins")
                p1_points += 1
            elif s2 > s1:
                print(f"{stat_name}: {s1} < {s2} → Player 2 wins")
                p2_points += 1
            else:
                print(f"{stat_name}: {s1} == {s2} → Draw")

        print(f"Points → {player1}: {p1_points} | {player2}: {p2_points}")

        if p1_points > p2_points:
            winner = player1
            print(f"🏆 Winner: {player1} using {c1[1]} ({c1[2]})")

        elif p1_points < p2_points:
            winner = player2
            print(f"🏆 Winner: {player2} using {c2[1]} ({c2[2]})")

        else:
            winner = "Draw"
            print("DRAW ROUND!")

        sql = "INSERT INTO battle_history (player1, player2, char1, char2, winner, p1_points, p2_points) VALUES (%s, %s, %s, %s, %s, %s, %s)"
        cursor.execute(sql, (player1, player2, c1[1], c2[1], winner, p1_points, p2_points))
        conn.commit()

    elif ch == 2:
        cursor.execute("Select * from battle_history")
        his = cursor.fetchall()
        print("History of battles played so far:")
        for bs in his:
            print(f"{bs[0]} | {bs[1]} ({bs[3]}) vs {bs[2]} ({bs[4]}) → Winner: {bs[5]} ({bs[6]} - {bs[7]})")

    elif ch == 3:
        run = 0

    else:
        print("Enter valid choice !")

cursor.close()
conn.close()
