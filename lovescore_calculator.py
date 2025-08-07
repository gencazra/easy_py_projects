def calculate_love_score(name1, name2):
    combined = (name1 + name2).lower()

    t = combined.count("t")
    r = combined.count("r")
    u = combined.count("u")
    e = combined.count("e")
    true_score = t + r + u + e

    l = combined.count("l")
    o = combined.count("o")
    v = combined.count("v")
    e2 = combined.count("e")  
    love_score = l + o + v + e2

   
    total_score = int(str(true_score) + str(love_score))

   
    print(f"Your love score is {total_score}")
    
calculate_love_score("Azra Genc", "Ali Bugra Tiryaki")
