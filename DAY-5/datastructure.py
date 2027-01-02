'''
    Data Structure:
    Data structure are different ways of organizing data on your computer, that can be used effectively.

    Algorithm:
    Algorithm is a steps defined to do the task.
    1.Correctness
    2.Efficiency

    Where you are going to use the data structure in project ? 
    1. For data proccessing in the project. user raw data --> proccessing --> output
      ex. 
      input(data) --> 35,34,monday,tuesday
      processing --> Arranging,sorting,combining
      output --> monday 35 , tuesday 34
    
    Types of Data Structure:

    1. Primitive
        a. Integer
        b. Float
        c. Charecter
        d. String
        e. Boolean
    2. Non Primitive
        a. Linear
            i. Static
                - Array
            ii. Dynamic
                - linkedlist
                - Stack
                - Queue
        b. Non Linear
            i. Tree
            ii. Graph

    Time Complexity:
        1. O(1) --> Constant time
            ex. array=[1,2,3,4]
            array[0] // It takes constant time to access first element.

        2. O(N) --> Linear time
            ex. array=[1,2,3,4,5]
            for i in array:
                print(i)
            // linear time since it is visiting every element of array

        3. O(log N) --> Logarithmic time
            ex. array=[1,2,3,4,5]
            for i in range(0,len(array),3):
                print(array[i])
            // Logarithmic  times since it is visiting only some elements.
        
        4. O(N**2) --> Quadratic time
            ex. array=[1,2,3,4,5]
            for x in array:
                for y in array:
                    print(x,y)
            // Looking at every index in the array twice

        5. O(2N) -->  Exponential time
            ex. 
            def fibonacci(n):
                if n <= 1:
                    return n
                return fibonacci(n-1)+fibonaccy(n-2)
            // Double recurion in fibonacci
    
            

'''
    
# Linear search algorithm:
# - Create  a function with two parameters which are an array and value 
# - Loop through the array and check if the current array element is equal to the value
# - If it is return the index at which the element is found 
# - if the value is never found return -1
# - Time Complexity --> O(N)

def linear_search(arr,s): # --> O(1)
    for i in range(0,len(arr)): # --> O(N)
        if arr[i] == s: # --> O(1)
            return i # --> O(1)
    else:
        return -1
a = [1,2,3,4,5,6,7] # --> O(1)
s = 7  # --> O(1)
index = linear_search(a,s) # Calling function

if index == -1: # --> O(1)
    print("-1")
else:
    print("Element found at index:",index)

# Total time complexity = O(1)+O(N) = O(N)



'''
    Binary Search Algorithm.
    
'''