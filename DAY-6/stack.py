'''
    Stack:
    it is an a data structure use to organize data. It works on the LIFO principal.
    Last in First out.
    ex. arranging the books.
    Stack operation:
         - Create stack
        - Push
        - pop
        - Peek
        - isEmpty
        - isFull
        - deleteStack

    Implementation of stack:
        1. using the list:
            - easy to implement
            - speed problem when it grows.
            - stack will implement using the list when the quantity of the element in stack are known.
        2. using the linkedlist:
            - Fast Performance
            - Implementation is not easy.
            - use linked list to implement stack if dont know the quantity of the elements in stack.
    
    Time Complexity for the Operation:-

                            Time Complexity      Space complexity

    1. Create Stack               O(1)              O(1)
    2. Push                   O(1)/O(n^2)           O(1)
    3. Pop                        O(1)              O(1)
    4. Peek                       O(1)              O(1)
    5. isEmpty                    O(1)              O(1)
    6. isFull                     O(1)              O(1)
    7. Delete entire stack        O(1)              O(1)
        
'''

# Implementation of Stack using a list.
import sys
class Stack:
    def __init__(self,data):
        self.stacksize = data
        self.myStack = []

    def isFull(self):
        if self.stacksize == len(self.myStack):
            return True
        else:
            return False

    def isEmpty(self):
        if len(self.myStack) == 0:
            return True
        else:
            return False

    def Push(self,value):
        if self.isFull():
            print("Stack is Full.")
        else:
            self.myStack.append(value)
            print("Element is pushed in stack.")

    def Display(self):
        if self.isEmpty():
            print("Stack is empty.")
        else:
            print(self.myStack)

    def Pop(self):
        if self.isEmpty():
            print("Stack is already empty.")
        else:
            print(self.myStack.pop())

    def Peek(self):
        if self.isEmpty():
            print("Stack is empty.")
        else:
            print("Top Element : ",self.myStack[-1])

    def DeleteStack(self):
        self.myStack = None
        print("Stack is deleted")


            

    

size = int(input("Enter the size of stack: "))
obj = Stack(size)
while True:
    print("<=============================================================>")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. isEmpty")
    print("5. isFull")
    print("6. Delete stack")
    print("7. Display")
    print("8. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter the value to push in stack: "))
        obj.Push(value)
    elif choice == 2:
        obj.Pop()
    elif choice == 3:
        obj.Peek()
    elif choice == 4:
        print(obj.isEmpty())
    elif choice == 5:
        print(obj.isFull())
    elif choice == 6:
        obj.DeleteStack()
    elif choice == 7:
        obj.Display()
    elif choice == 8:
        sys.exit()
    else:
        print("Enter the valid input.")





