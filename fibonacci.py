# fibonacci.py

def fibonacci(n):
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_fib = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_fib)
    return fib_sequence

if __name__ == '__main__':
    first_10_fib = fibonacci(10)
    print(first_10_fib)