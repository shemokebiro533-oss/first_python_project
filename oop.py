#define a class
from pickletools import string1


class Students:

    # define a constructor
    def __init__(self, name,score):
        self.name = name
        self.score = score

    # define a method
    def display(self):
        print(f"Name: {self.name} score: {self.score}")

    # define a method to check if student passes
    def check_pass(self):
            return self.score>=50

    # create objects
s1=Students("Francis", 85)
s2=Students("Erick", 40)

# use methods

s1.display()
print(f"passed status: {s1.check_pass()}")