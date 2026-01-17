def calculate_love_score(name1,name2):
    len_of_name1 = name1.lower()
    len_of_name2 = name2.lower()
    t = len_of_name1.count('t') + len_of_name2.count("t")
    r = len_of_name1.count('r') + len_of_name2.count("r")
    u = len_of_name1.count('u') + len_of_name2.count("u")
    e = len_of_name1.count('e') + len_of_name2.count("e")
    first_digit = t + r + u + e

    l = len_of_name1.count('l') + len_of_name2.count("l")
    o = len_of_name1.count('o') + len_of_name2.count("o")
    v = len_of_name1.count('v') + len_of_name2.count("v")
    second_ditit = l + o + v
    
    score = int(first_digit + second_ditit)
    print(score)

calculate_love_score(name1="Amit" , name2="Shweta")