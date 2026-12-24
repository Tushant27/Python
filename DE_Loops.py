fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x)

for x in fruits:                              //It will print "apple" and a
  print(x)                                                                p
  for i in x:                                                             p
    print(i)                                                              l
                                                                          e

for i in range(1,101):                         // it will print 1 to 100 (ramge n-1)
    print(i)



# ----------------------------------while loop-----------------------------------------

# Write a Python program using a while loop that:
# 1. Processes records until all 10 records are completed.
# 2. Prints the current record number.
# 3. Increments processed_records by 1 after processing each record.
# 4. After completing all records, prints "All records processed successfully!".

total_records = 10
processed_records = 0

while(processed_records!=10):
      processed_records=processed_records + 1
      print("Processing record : ",processed_records)

print("All records processed successfully!")      
Yo
