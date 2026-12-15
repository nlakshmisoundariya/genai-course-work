def average(marks):
    return sum(marks)/len(marks)
# print(average([78,85,90]))

def grade(avg, pass_mark=40): #avg, pass_mark are parameters
    if avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= pass_mark:
        return "C"
    else:
        return "F"
# print(grade(45))
# print(grade(45,50))
# print(grade(45,pass_mark =50)) #values passed are arguments

def report(name, marks):
    avg = average(marks)
    return f"{name}: average {avg:.1f}, grade {grade(avg)}"
print(report("Karan",[78,85,90]))

def is_pass(marks,pass_mark=50):
    return average(marks) >= pass_mark
# print(average([35,42,38]))
print(is_pass([35,42,38]))
print(is_pass([35,42,38],pass_mark = 35))