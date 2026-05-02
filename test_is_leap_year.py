# Leap year rules:
# 1. Divisible by 400 → leap year
# 2. Divisible by 100 but not 400 → not a leap year
# 3. Divisible by 4 but not 100 → leap year
# 4. Not divisible by 4 → not a leap year

from leap_year import is_leap_year

def test_divisible_byt_400_is_leap_year():
    assert is_leap_year (2000) == True

def test_divisible_by_100_not_400_is_not_leap_year():
    assert is_leap_year (1900) == False

def test_divisible_by_4_not_100_is_leap_year():
    assert is_leap_year (2024) == True

def test_not_divisible_by_4_is_not_leap_year():
    assert is_leap_year (2023) == False