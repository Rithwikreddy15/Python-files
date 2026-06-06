class Queue:
    def __init__(self):
        self.items = []
        self.front = self.rear = 0
        self.size = 3

    def enqueue(self, data):
        if self.size == self.rear:
            print('queue overflow')
        else:
            self.items.append(data)
            self.rear += 1

    def dequeue(self):
        if self.front == self.rear:
            print("queue underflow")
        else:
            data = self.items.pop(0)
            self.rear -= 1
            print(data)


# Test
queue = Queue()
queue.enqueue(100)
queue.enqueue(200)
queue.enqueue(300)
queue.enqueue(400)   # overflow
queue.dequeue()
queue.dequeue()
queue.dequeue()
queue.dequeue()      # underflow
