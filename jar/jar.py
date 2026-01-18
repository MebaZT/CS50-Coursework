class Jar:
    def __init__(self, capacity=12):
        self.capacity = int(capacity)
        self.size = 0

    def __str__(self, n=0):
        if self.capacity < self.size:
            raise ValueError("Cookies can't exceed the capacity")
        return "🍪" * self.size

    def deposit(self, n=0):
        self.size = self.size + int(n)
        if self.capacity < self.size:
            raise ValueError("Cookies can't exceed the capacity")

    def withdraw(self, n=0):
        self.size = self.size - int(n)
        if self.capacity < self.size:
            raise ValueError("Cookies can't exceed the capacity")
        if self.size < 0:
            raise ValueError("Cookies can't be less than 0")

    @property
    def capacity(self):
        return self._capacity
    @capacity.setter
    def capacity(self, capacity):
        if capacity < 0:
            raise ValueError("Capacity can't be less than 0")
        else:
            self._capacity = capacity

    @property
    def size(self):
        return self._size
    @size.setter
    def size(self, size):
        if size < 0:
            raise ValueError("Number of cookies can't be negative")
        else:
            self._size = size


def main():
    capacity = input("Jar capacity: ")
    jar = Jar(capacity)
    print(f"Jar capacity is now {jar.capacity}")
    deposited = input("Deposite: ")
    jar.deposit(deposited)
    print(jar)
    print(jar.size)
    withdrawing = input("Withdarw: ")
    jar.withdraw(withdrawing)
    print(jar)
    print(jar.size)



if __name__ == "__main__":
    main()
