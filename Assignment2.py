# ASSIGNMENT-2


def calculate_grade(score):
    if score>50:
        print("INVALID INPUT")
    if score<=10:
        print("E grade")
    elif score>=11 and score<=20:
        print("D grade")
    elif score>=21 and score<=30:
        print("C grade")
    elif score>=31 and score<=40:
        print("B grade")
    elif score>=41 and score<=50:
        print("A grade")



#getValue
def getValue(value):
    det ={
        "p": "PrepBytes",
        "P": "PrepBytes",
        "Z": "Zenith",
        "z": "Zenith",
        "E": "Expert Coder",
        "e": "Expert Coder",
        "D": "Data Structure",
        "d": "Data Structure",
    }
    print(det.get(value, "Invalid Input"))


#MAXIMUM VALUE
def Max_value(A,B,C):
    print(max(A,B,C))

#Second Smallest

def second_smallest(val):
    lis=[]
    lis.extend(val)
    lis.sort()
    print(lis[1])



#ACUTE OR OBTUSE
def angle(A,B,C):
    if(A<90 and B<90 and C<90):
        print("ACUTE ANGLE")
    else:
        print("OBTUSE ANGLE")

def main():
    print("ENTER YOUR CHOICE")
    choice = int(input())

    if choice == 1:
        A = int(input())
        # B = int(input())
        calculate_grade(A)

    elif choice == 2:
        A = raw_input()
        # B = int(input())
        getValue(A)

    elif choice == 3:
        A = int(input())
        B = int(input())
        C = int(input())
        Max_value(A, B, C)

    elif choice == 4:
        N = list(input("ENTER LIST OF VALUES:"))
        second_smallest(N)

    elif choice == 5:
        A = int(input())
        B = int(input())
        C = int(input())
        angle(A, B, C)

    else:
        print("Invalid Choice")


if __name__ == "__main__":
    main()