salary = int(input('nhap so tien: '))
print('---hoa don---')
if salary >= 500000:
    salary = salary - (salary * 0.1)
    print(salary)
else:
    print(salary)
