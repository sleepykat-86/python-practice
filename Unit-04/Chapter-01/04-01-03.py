user_list = []

for i in range(5):
    item = input()
    user_list.append(item)

print(user_list)

start_slice = int(input())
end_slice = int(input())
print(user_list[start_slice: end_slice])
