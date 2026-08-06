quiz = [
    ["1. What is MS Dhoni's jersey number in international cricket?",
        "A) 7", "B) 10", "C) 12", "D) 99"],
    ["2. In which year did Dhoni lead India to the ICC Cricket World Cup title?",
        "A) 2007", "B) 2011", "C) 2013", "D) 2015"],
    ["3. Which IPL team has Dhoni captained for the majority of his career?", "A) Mumbai Indians",
        "B) Royal Challengers Bangalore", "C) Chennai Super Kings", "D) Sunrisers Hyderabad"],
    ["4. Which year did Dhoni retire from international cricket?",
        "A) 2019", "B) 2020", "C) 2021", "D) 2022"],
    ["5. What was Dhoni's role before becoming a full-time cricketer?",
        "A) Railway Ticket Collector", "B) Bank Clerk", "C) Police Constable", "D) School Teacher"],
    ["6. Which helicopter shot moment is most famous or the 2011 World Cup final six was hit off which bowler?",
        "A) Lasith Malinga", "B) Nuwan Kulasekara", "C) S. L. Malinga", "D) Thisara Perera"],
    ["7. Against which team did Dhoni make his international debut?",
        "A) Australia", "B) Pakistan", "C) Bangladesh", "D) Sri Lanka"]
]
correct_options = [
    "a",
    "b",
    "c",
    "b",
    "a",
    "b",
    "c"
]

display_answer = [
    "A) 7",
    "B) 2011",
    "C) Chennai Super Kings",
    "B) 2020 (August 15, 2020)",
    "A) Railway Ticket Collector (at Kharagpur railway station)",
    "B) Nuwan Kulasekara",
    "C) Bangladesh"
]

score = 0

print("""
=========================================================================================================================
                                                     PYTHON QUIZ
=========================================================================================================================
""")


Start = input("Press Enter To Start: ")
if Start == "":
    for x in range(len(quiz)):
        print(quiz[x][0])

        for y in range(1, 5):
            print(quiz[x][y])

        while True:
            user_answer = input("Your Answer: ").lower()
            if user_answer in ("a", "b", "c", "d"):
                break
            else:
                print("Invalid Input, Enter only a, b, c, d")

        if user_answer == correct_options[x]:
            print("Correct!!✅")
            print()
            score += 1

        else:
            print("Wrong!!❎")
            print(display_answer[x])
            print()

    print("""
=========================================================================================================================
                                                    QUIZ FINISHED
=========================================================================================================================
""")
    print(f" Your Score : {score}/{len(quiz)}")
    percentage = (score / 7) * 100
    print(f"Percentage: {percentage:.2f}%")

    if score == (7):
        print("You are a True MSD fan")
    elif score >= (5):
        print("You are a fan of MSD")
    elif score >= (3):
        print("Stop calling yourself MSD fan")
    else:
        print("Just stop Retire Dude")


else:
    print("Invalid Key Pressed")
