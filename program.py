#Name: Kroerkrit Lueanloi 
#Student ID: 6406021622087

class Queue:
    def __init__(self, limit=5):
        self.items = []
        self.limit = limit
        self.front = 0
        self.rear = -1
        self.size = 0

    def isEmpty(self):
        return self.size == 0

    def isFull(self):
        return self.size == self.limit

    def enQueue(self, item):
        if self.isFull():
            print("Queue is overflow")
        else:
            self.items.append(item)
            self.rear += 1
            self.size += 1

    def deQueue(self):
        if self.isEmpty():
            print("Queue is underflow")
        else:
            self.items.pop(0)
            self.size -= 1
            self.rear = self.size - 1

    def printqueue(self):
        for i in range(self.size):
            print(self.items[i], end=' ')
        print()


print("------ Test Case 1: Queue Full ------")
q1 = Queue(5)
student_id_digits = [6, 2, 2, 0, 8, 7] 

for digit in student_id_digits:
    q1.enQueue(digit)

q1.printqueue()

print("\n------ Test Case 2: Queue Empty ------")
q2 = Queue(6)

for digit in student_id_digits:
    q2.enQueue(digit)

q2.printqueue()

for i in range(7): 
    q2.deQueue()