import math_utils
from math_utils import square
import string_utils
import shop_package.discount as disc
from shop_package.billing import calculate_total,apply_tax





print(square(3))
print(math_utils.add(2,3))
print(math_utils.subtract(3,2))
print("________________________________________")

import string_utils
print(string_utils.capitalize_words('abc'))
print(string_utils.reverse_string('abc'))
print(string_utils.word_count('Hello I am Yash'))
print("________________________________________")


print(disc.apply_discount(1000,10))
print(calculate_total([100,200,300]))
print(apply_tax(500))