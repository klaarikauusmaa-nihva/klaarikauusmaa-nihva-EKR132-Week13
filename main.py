from animal import Animal, Cat
from animal import Animal, Dog

my_cat = Cat("Miku")
my_dog = Dog("Bossu")
neighbours_dog = Dog("Suusi")

"""for i in range(10):
    my_cat.sleep() """


my_cat.cat_sees(my_dog)
my_cat.cat_sees(my_cat)
my_cat.cat_sees(neighbours_dog)