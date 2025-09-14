def positive_feedback(l):
    rating45=l.count(4)+l.count(5)
    rating=(rating45/len(l))*100
    return rating
strrating=input("ratings=")
listrating=[int(x) for x in strrating.split(",")]
if(len(listrating)==0):
    print("No rating is given")
else:
    rating=positive_feedback(listrating)
    print(f"positive Feedback:{rating}%")