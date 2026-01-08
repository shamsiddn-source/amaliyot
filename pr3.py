key = ['S001', 'S002', 'S003', 'S004']
key2 = ['Adina Park', 'Leyton Marsh', 'Duncan Boyle', 'Saim Richards']
value = [85, 98, 89, 92]
lst = []
for i in range(len(key)):
    lst.append({key[i]: {key2[i]: value}})
print(lst)