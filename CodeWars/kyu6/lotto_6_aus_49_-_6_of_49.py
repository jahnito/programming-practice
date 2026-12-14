"""
https://www.codewars.com/kata/57a98e8172292d977b000079/train/python

In Germany we have "LOTTO 6 aus 49". That means that 6 of 49 numbers are drawn as winning combination.
There is also a "Superzahl", an additional number, which can increase your winning category.

In this kata you have to write two methods.

def number_generator():

def check_for_winning_category(your_numbers, winning_numbers):

The first method is for drawing the lottery numbers.
You have to create an array with 7 random numbers. 6 from these are from 1 - 49.
Of course every number may only occur once.
And the 7th number is the "Superzahl". A number from 0 - 9. This number is independent from the first six numbers.
The first 6 numbers have to be in ascending order.

A result could be:
4, 9, 17, 22, 25, 35, 0
Or:
4, 18, 22, 34, 41, 44, 4

The second method should check a given number against the winning combination and have to return the winning category:

1  - 6 numbers and Superzahl match
2  - 6 numbers match
3  - 5 numbers and Superzahl match
4  - 5 numbers match
5  - 4 numbers and Superzahl match
6  - 4 numbers match
7  - 3 numbers and Superzahl match
8  - 3 numbers match
9  - 2 numbers and Superzahl match
-1 - if the numbers do not match any of the rules above



Have fun coding it and please don't forget to vote and rank this kata! :-)

I have created other katas. Have a look if you like coding and challenges.
"""
from random import randint


def number_generator() -> list[int]:
    numbers = set()
    while len(numbers) < 6:
        numbers.add(randint(1, 49))
    numbers = sorted(numbers)
    numbers.append(randint(0, 9))
    return numbers


def check_for_winning_category(your_numbers, winning_numbers):
    count_numbers = 0

    for my_num in your_numbers[:-1]:
        if my_num in winning_numbers[:-1]:
            count_numbers += 1

    is_match_supernum = your_numbers[-1] == winning_numbers[-1]

    if count_numbers == 6 and is_match_supernum:
        return 1
    if count_numbers == 6 and not is_match_supernum:
        return 2
    if count_numbers == 5 and is_match_supernum:
        return 3
    if count_numbers == 5 and not is_match_supernum:
        return 4
    if count_numbers == 4 and is_match_supernum:
        return 5
    if count_numbers == 4 and not is_match_supernum:
        return 6
    if count_numbers == 3 and is_match_supernum:
        return 7
    if count_numbers == 3 and not is_match_supernum:
        return 8
    if count_numbers == 2 and is_match_supernum:
        return 9
    return -1


def assert_equal(numbers_a, numbers_b, result_n):
    result = check_for_winning_category(numbers_a, numbers_b)
    print(f'Ожидаемое число {result_n}, полученное число {result}')
    assert result == result_n


if __name__ == '__main__':
    assert_equal([1, 2, 3, 4, 5, 6, 0], [1, 2, 3, 4, 5, 6, 0], 1)
    assert_equal([1, 2, 3, 4, 5, 6, 0], [1, 2, 3, 4, 5, 6, 1], 2)
    assert_equal([1, 2, 3, 4, 5, 10, 0], [1, 2, 3, 4, 5, 6, 0], 3)
    assert_equal([1, 2, 3, 4, 5, 10, 0], [1, 2, 3, 4, 5, 6, 1], 4)
    assert_equal([1, 2, 3, 4, 10, 11, 0], [1, 2, 3, 4, 5, 6, 0], 5)
    assert_equal([1, 2, 3, 4, 10, 11, 0], [1, 2, 3, 4, 5, 6, 1], 6)
    assert_equal([1, 2, 3, 9, 10, 11, 0], [1, 2, 3, 4, 5, 6, 0], 7)
    assert_equal([1, 2, 3, 9, 10, 11, 0], [1, 2, 3, 4, 5, 6, 1], 8)
    assert_equal([1, 2, 8, 9, 10, 11, 0], [1, 2, 3, 4, 5, 6, 0], 9)
    assert_equal([1, 2, 8, 9, 10, 11, 0], [1, 2, 3, 4, 5, 6, 1], -1)
