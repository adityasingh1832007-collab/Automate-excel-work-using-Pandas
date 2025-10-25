import csv
with open('data.csv','w',newline=' ') as file:
    writer = csv.writer(file)
    writer.writerow(["Name","age"])
    writer.writerow(["adi",18])
# reading  from a csv
with open('data.csv','r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
