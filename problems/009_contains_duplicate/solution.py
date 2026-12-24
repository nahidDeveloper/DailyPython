print('helllo')

mylist = [1,2,3,4,5,6,11,12,1]


def contains_duplicate(numbers:list[int])-> bool:
    mySet = set(()) # Only way to create an empty set
    for i in range(len(numbers)):
        if numbers[i] in mySet:
            print('duplicate found which is',numbers[i])
            return True
            
        mySet.add(numbers[i])
    return False

