#shopping products
prod1 = float(input("Enter price of product1:"))
prod2 = float(input("Enter price of product2:"))
total = prod1 + prod2
print("Total:",total)
high = max(prod1,prod2)
low = min(prod1,prod2)
print("Higher price:",high)
print("Lower price:",low)


#student marks
marks = float(input())
total = float(input())
percentage = (marks / total) * 100
print(f"{percentage:.2f}")


#delivery distance calculator
distance = float(input())
print(int(distance))

#Room Flooring Calculator
length = float(input("Enter length:"))
width = float(input("Enter width:"))
area = length*width
perimeter = 2*(length+width)
print(f"Area:{area:.2f}")
print(f"Perimeter:{perimeter:.2f}")

#packaging calculator
items = int(input())
cap = int(input())
ans = items//cap
if items%cap!=0:
 ans+=1
print(ans)
