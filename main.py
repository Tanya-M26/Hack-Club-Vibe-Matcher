#Vibe Matcher?
#Tanya Mathur
#Decemver 23, 2026
#London, Ontario

ans = 0
players = 0
chill = mix = wild = 0

while True:
    questions = [
        """"
            1. After a long day
                    a) Relax alone doing whatever
                    b) Socialize with people
                    c) Contemplate life
        """,

        """"
            2. Your ideal life pace
                    a) Calm and slow
                    b) Busy and social
                    c) Unpredictable everyday
        """,

        """"
                3. Your typical music vibe
                    a) Chill / lofi / calm
                    b) Pop / hype / party
                    c) Expiremental / chaotic
        """,
        """"
                4. Your loved ones describe you as
                    a) Calm
                    b) The Wildcard
                    c) The Clown
        """,

        """"
                5. Your ultimate goal in life
                    a) Build meaningful relationships 
                    b) Make a difference and solve a problem
                    c) Make the most out of life and have fun
        """
    ]

    def check_answer():
        while True:
            answer = input("Answer (a, b or c) : ").lower().strip()
            if answer in ["a", "b", "c"]:
                return answer
            answer = ("Oops! Please answer a, b, or c.")

    for q in questions:
        print(q)
        ans = check_answer()
        
        if ans == "a":
            chill += 1
        elif ans == "b":
            mix += 1
        else:
            wild += 1

    if chill > mix > wild:
                print("""You just might be a villain in disguisee. 
                Your celbrity twin is Billie Eilish or Drake.
                Your personality is close to INFJ.
                People must have be a little careful around you, but also cherish you more. 
                """)

    elif mix > chill > wild:
        print("""You just might be the a switch, wo can decide when to turn on anf off.. 
        Your celbrity twin is Zendara or Tom Holland.
        Your personality is close to ENTP.
        You might posess a super power to adapt to various situations and handle life's biggest storms. 
        """)

    else:
        print("""You just might be the soul of parties. 
        Your celbrity twin is Charli XCX or Tyler, The Creator.
        Don't you every get tired smiling?
        Your personality is close to ENFP.
        Keep up the smile for it is rare and will take you places.
        """)


    play_again = input("Would you like to play again? Enter Y to replay E to exit.").upper()
    if play_again == "Y":
        continue
    if play_again == "E":
        print ("Thanks for playing! Hope you learnt something")
        exit()
