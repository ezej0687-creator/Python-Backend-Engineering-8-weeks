def student_id():
    student_ids = [
    102, 115, 128, 140, 155,
    167, 180, 195, 210, 225,
    240, 255, 270, 285, 300
]
    print("-----------------------------------")
    print("WELCOME TO JOSHTECH STUDENT SEARCH")
    print("-----------------------------------")
    print("\n")
    
    print("1. Linear Search")
    print("2. Binary Search")
    print("\n")
    option = int(input("Choose an Option: "))
    
    index = 0
    user_input = int(input("> "))
    target = user_input
    counter = 1
    
    low = 0
    high = len(student_ids) -1
    count = 0
    
    if option == 1:
        print("1. Linear Search")
        while index < len(student_ids):
            if student_ids[index] == target:
                print(f"{counter}. {target} Student ID Found!")
                print(f"Index: {index}")
                break
            index += 1
            counter += 1
        else:
            print(f"{target} Student ID Not Found")
            print(f"Number of comparisons: {counter}")
    
    elif option == 2:
        print("2. Binary Search")
        
        while low <= high:
            mid = (low + high) // 2
            count += 1
            
            if target == student_ids[mid]:
                print(f"{count}. {target} Student ID Found")
                print(f"Number of comparison: {count}")
                break
            elif target > student_ids[mid]:
                low = mid + 1
            else:
                high = mid - 1
        else:
            print(f"Number of Comparison: {count}")
            print(f"{target} Student ID Not Found!")
    else:
        print("Invalid option!")
        
student_id()