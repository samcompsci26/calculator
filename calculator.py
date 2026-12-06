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
# calculate powers
def power(a,b):
	return a**b



def main():
	while True:
		operation = 0
		while operation not in range(1,7):
			operation = int(input("what operation would you like to proceed with? \n" \
			"1. add\n" \
			"2. subtract\n" \
			"3. multiply\n" \
			"4. divide\n" \
			"5. circle area\n" \
			"6. powers\n"))
			if operation not in range(1,7):
				print("Enter a number in range of 1 to 6 inclusive.\n")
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
		elif operation == 6:
			a = float(input("Enter a number:  "))
			b = float(input("Enter a power:  "))
			print("Result:", power(a,b))

if __name__ == "__main__":
	main()
