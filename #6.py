# Python 과제 #6
# 강의 노트 7

# 39
def print_odds(n):
    for i in range(1, n+1, 2):
        print(i, end=' ')
    print()

num = int(input("양수를 입력해 주세요: "))
print_odds(num)

# 40
def print_if_multiple_of_3(n):
    if n % 3 == 0:
        print(n, "은 3의 배수입니다.")
    else:
        print(n, "은 3의 배수가 아닙니다.")

num = int(input("숫자를 입력해 주세요: "))
print_if_multiple_of_3(num)

# 41
def max_min(a, b, c, d):
    nums = [a, b, c, d]
    return max(nums), min(nums)

a = int(input("첫 번째 숫자: "))
b = int(input("두 번째 숫자: "))
c = int(input("세 번째 숫자: "))
d = int(input("네 번째 숫자: "))

maximum, minimum = max_min(a, b, c, d)
print("최댓값:", maximum)
print("최솟값:", minimum)

# 42
def print_odds2(n):
    for i in range(1, n+1, 2):
        print(i, end=' ')
    print()

num = int(input("양수를 입력해 주세요: "))
print_odds2(num)

# 43
def factorial(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

n = int(input("정수 n을 입력해 주세요: "))
print(f"{n}! =", factorial(n))

# 44
def sum_products(i, j):
    total = 0
    for a in range(1, i+1):
        for b in range(1, j+1):
            if a * b >= 30:
                total += a * b
    return total

i = int(input("i를 입력해 주세요: "))
j = int(input("j를 입력해 주세요: "))

print("총 합은:", sum_products(i, j))


# 45
def cumulative_sum(lst):
    total = 0
    result = []
    for num in lst:
        total += num
        result.append(total)
    return result

a = [1, 2, 3, 4, 5]
print("리스트:", a)
print("누적합은:", cumulative_sum(a))