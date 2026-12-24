#The Vibe Matcher
#Tanya Mathur
#December 23, 2026
#London, Ontario

import time
ans = 0
players = 0

while True:
    #Questions list
    questions = [
        """
            1. After a long day you: 
                    a) Relax alone doing whatever
                    b) Socialize with people
                    c) Contemplate life
        """,

        """
            2. Your ideal life pace: 
                    a) Calm and slow
                    b) Busy and social
                    c) Unpredictable everyday
        """,

        """
                3. Your typical music vibe:
                    a) Chill / lofi / calm
                    b) Pop / hype / party
                    c) Expiremental / chaotic
        """,
        """
                4. Your loved ones describe you as:
                    a) Calm
                    b) The Wildcard
                    c) The Clown
        """,

        """
                5. Your ultimate goal in life:
                    a) Build meaningful relationships 
                    b) Make a difference and solve a problem
                    c) Make the most out of life and have fun
        """
    ]

    #Answer validity checker function
    def check_answer():
        while True:
            print("")
            answer = input("Please enter your answer (a, b, or c) : ").lower().strip()
            if answer in ["a", "b", "c"]:
                return answer
            time.sleep(1)
            print("Oops! Please answer a, b, or c.")
            print("")

    print("")
    players = int(input("Welcome to the Vibe Matcher! How many users are running this program?"))
    for n in range(players):
        print(f"--- The Vibe Matcher - Player {n+1} ---")
        chill = mix = wild = 0
        print("")

        #Ask questions by looping through questions and running function
        for q in questions:
            print(q)
            ans = check_answer()

            #Calculating result
            if ans == "a":
                chill += 1
            elif ans == "b":
                mix += 1
            else:
                wild += 1

        if chill >= mix and chill >= wild:
            print("")
            print("Analyzing results...")
            time.sleep(1)
            print("")
            print("""You are a quiet visionary. You can decide to save the day when you want to, but you need to be understood more by people around you. 
            Celebrity Twin: Billie Eilish or Drake
            Approximate Personality Type: INFJ
            Fearless Challenge: Channel your energy into completing one task today!
            """)

        elif mix >= chill and mix >= wild:
            print("")
            print("Analyzing results...")
            time.sleep(1)
            print("")
            print("""You are a true wildcard who drives well in many of life's lanes.
            Celebrity Twin: Zendaya or Tom Holland
            Approximate Personality Type: ENTP
            Fearless Challenge: Figure out one thing you want to or already excel at and work on it!
            """)

        else:
            print("")
            print("Analyzing results...")
            time.sleep(1)
            print("")
            print("""You are the main character or the soul of parties. Don't you ever get tired smiling? Keep it up for it is rare and it will take you places.
            Celebrity Twin: Charli XCX or Tyler, The Creator
            Approximate Personality Type: ENFP
            Fearless Challenge: Turn down the outside noise and dream or create something purely for yourself.
            """)


    play_again = input("Would you like to play again? Enter Y to replay E to exit.").upper()
    if play_again == "Y":
        continue
    if play_again == "E":
        print ("Thanks for playing! Hope you learnt something!")
        exit()
