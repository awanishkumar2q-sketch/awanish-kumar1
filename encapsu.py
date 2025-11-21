class demo:
    def __init__(self):
        self.name="p21"
        self.__age = 21
        self._height=180

    def show(self):
        print(f"{self.name} {self.__age} {self._height}")

obj=demo()
obj.show()