#create the two sets of two guests lists
set1 = {'a', 'b', 'c', 'd', 'e'}
set2 = {'b', 'd', 'v', 'x', 'y', 'z'}

#find union of two sets
union = set1.union(set2)

#converting set into lists
#to find total guests to be invited in party
total_guests = list(union)

print("total guests to be invited in party are :", len(total_guests))
print("guest list :", total_guests)