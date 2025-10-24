#---------------------------
#---function recursion------
#---------------------------


'''

def cleanWord(word):

    if len(word) == 1 :

        return  word

    print(f"print start function {word}")

    if word[0] == word[1] :

        print(f"print Before condition {word}")

        return cleanWord(word[1:])

    print(f"print Before Return {word}")

    return word[0] + cleanWord(word[1:])

    # stash [ ]

print(cleanWord("wwwoooooooorld"))



'''
'''
def tri_recursion(k):
  if(k > 0):
    result = k + tri_recursion(k - 1)
    print(result)
  else:
    result = 0
  return result

print("Recursion Example Results:")
tri_recursion(6)

'''


'''
def factorial(n):
  if n == 0:
    return 1  # حالة التوقف
  return n * factorial(n - 1)  # استدعاء ذاتي

# بص هنا 5 في الداله -1 لغايه لما n تساوي صغر الداله هتقف
# 5*4*3*2*1=120

print(factorial(5))  # الناتج: 120


'''


'''
def fibonacci(n):
  if n <= 1:
    return n  # حالة التوقف
  return fibonacci(n - 1) + fibonacci(n - 2)  # استدعاء ذاتي
# 5 + 3 = 8 
# (6 -1 ) + (5 -2)=8


print(fibonacci(6))  # الناتج: 8

'''


'''
def sum_numbers(n):
  if n == 0:
    return 0  # حالة التوقف
  return n + sum_numbers(n - 1)  # استدعاء ذاتي

# هنا عاوز الداله عند 10  يبق هنجيب الداله عند 9 وهنجمع عليها الداله 10
# sum_numbers(10) = 10 + 45 = 55
# جبنا منين 45 !! من الداله رقم 9

print(sum_numbers(10))  # الناتج: 55

'''

'''
def binary_search(arr, target, left, right):
  if left > right:
    return -1  # حالة التوقف (العنصر غير موجود)

  mid = (left + right) // 2
  if arr[mid] == target:
    return mid  # العنصر موجود
  elif arr[mid] > target:
    return binary_search(arr, target, left, mid - 1)  # ابحث في النصف الأيسر
  else:
    return binary_search(arr, target, mid + 1, right)  # ابحث في النصف الأيمن


numbers = [1, 3, 5, 7, 9, 11]
print(binary_search(numbers, 5, 0, len(numbers) - 1))  # الناتج: 3
'''



'''
def tower_of_hanoi(n, source, target, auxiliary):
  if n == 1:
    print(f"Move disk 00 from {source} to {target} ")
    return
  tower_of_hanoi(n - 1, source, auxiliary, target)
  print(f"Move disk {n} from {source} to {target}")
  tower_of_hanoi(n - 1, auxiliary, target, source)

tower_of_hanoi(3, 'A', 'C', 'B')


'''



'''
def draw_triangle(n):
  if n == 0:
    return  # حالة التوقف
  draw_triangle(n - 1)  # استدعاء ذاتي
  print('*' * n)


draw_triangle(5)

'''
