# index starts from 1
# if a node is at i 
# left child = 2*i
# right child = 2*i+1
# parent = i//2

class Minheap():
    def __init__(self):
        self.l = [None]*100
        self.idx = 1
    def top(self):
        return self.l[1]
    
    def push(self,val):
        self.l[self.idx] = val
        i = self.idx
        self.idx+=1
        while i != 1: #swapping i with parent
            if self.l[i//2] > self.l[i]:
                 self.l[i//2] , self.l[i] = self.l[i] , self.l[i//2]
            else: 
                break
            i = i//2
    def size(self) :
        return self.idx -1 
    def pop(self):
        if self.idx == 1:  # Guard against popping from an empty heap
            return None

        self.idx -= 1
        val = self.l[1]
        self.l[1] = self.l[self.idx]
        i = 1

        while True:
            le = 2 * i
            r = 2 * i + 1

            if le > self.idx - 1:
                break

            if r > self.idx - 1:
                if self.l[le] < self.l[i]:
                    self.l[i], self.l[le] = self.l[le], self.l[i]
                    i = le
                break

            if self.l[le] < self.l[r]:
                if self.l[le] < self.l[i]:
                    self.l[i], self.l[le] = self.l[le], self.l[i]
                    i = le
                else:
                    break
            else:
                if self.l[r] < self.l[i]:
                    self.l[i], self.l[r] = self.l[r], self.l[i]
                    i = r
                else:
                    break

        return val
                
            
        
l = Minheap()
l.push(59)
l.push(50)
l.push(59)
l.push(5945)
l.push(12)
l.push(126)
l.push(986)
print(l.top())
print(l.size())
l.pop()
l.pop()
print(l.top())
print(l.size())