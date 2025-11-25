def fibonacci(n):
  first = 0
  second = 1
  if n <= 0:
    print("Please enter a positive integer")
  elif n == 1:
    print("Fibonacci sequence:", first)
  else:
    print("Fibonacci sequence:")
    print(first, end=" ")
    print(second, end=" ")
    for i in range(2, n):
      third = first + second
      print(third, end=" ")
      first = second
      second = third
      n=n-1

n = int(input("Enter a number: "))
fibonacci(n)