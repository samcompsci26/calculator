# SCCM4910 lab project - a four-operation calculator
#add
def add(a,b):
	return a+b

#subtract
def subtract(a,b):
	return a-b

#multiply
def multiply(a,b):
	return a*b

#divide
def divide(a,b):
	return a/b

#calculate circle area
def circle_area(r):
	if r >= 0:
		return 3.14*r**2
	else:
		return "Error"

def main():
	while True:
		operation = 0
		while operation not in range(1,6):
			operation = int(input("what operation would you like to proceed with? \n" \
			"1. add\n" \
			"2. subtract\n" \
			"3. multiply\n" \
			"4. divide\n" \
			"5. circle area\n" ))
			if operation not in range(1,6):
				print("Enter a number in range of 1 to 5 inclusive.\n")
		if operation in range(1,5):
			a = float(input("Enter a number:  "))
			b = float(input("Enter a second number:  "))
		if operation == 1:
			print("Result:", add(a,b))
		elif operation == 2:
			print("Result:", subtract(a,b))
		elif operation == 3:
			print("Result:", multiply(a,b))
		elif operation == 4:
			print("Result:", divide(a,b))
		elif operation == 5:
			r = float(input("enter a radius"))
			print("Result:", circle_area(r))

if __name__ == "__main__":
	main()
