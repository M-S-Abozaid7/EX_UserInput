class Bag:
    def __init__(self):
        self.items=[]
        self.ndx=-1
    def add(self,item):
        self.items.append(item)
    def isempty(self):
        return len(self.items) == 0 
    def remove(self,item):
        assert item in self.items, f"{item} not in the bag"
        ndx=self.items.index(item)
        self.items.pop(ndx)
    def __len__(self):
        return len(self.items)
    def __contains__(self,item):
        return item in self.items
    def __iter__(self):
        return self
    def __next__(self):
        if self.ndx<len(self)-1:
            self.ndx+=1
            return self.items[self.ndx]
        else:
            raise StopIteration
b=Bag()
b.add("aa")
b.add("cc")
print(len(b))
print("d" in b)
for x in b:
    print(x)