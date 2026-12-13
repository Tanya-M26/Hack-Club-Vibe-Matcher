#The Vibe Matcher
#December 13. 2026

print("The Vibe Matcher")

chill = mix = wild = 0

q1 = input("""
1. After a long day"
    a) Relax alone doing whatver
    b) Socialize with people
    c) Contemplate life

Answer: """)

q2 =  input("""
1. Your ideal life pace
    a) Calm and slow
    b) Busy and social
    c) Unpredictable everyday

Answer: """)

q3 = input("""
1. Your typical music vibe
    a) Chill / lofi / calm
    b) Pop / hype / party
    c) Expiremental / chaotic

Answer: """)

q4 = input("""
1. Your loved ones describe you as
    a) Calm
    b) The Wildcard
    c) The Clown

Answer: """)

q5 = input("""
1. Your ideal goal in life
    a) Build meaningful relationships 
    b) Make a difference and solve a problem
    c) Make the most out of life and have fun

Answer: """)

for q in [q1, q2, q3, q4, q5]:
    if q == "a":
        chill += 1
    elif q == "b":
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