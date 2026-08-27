import pandas as pd

#Read student data from csv file
data["Total"] = data[["Python","Marks","Data Science"]].sum(axis=1)

#calculate average marks
data["Averge"]=data["Total"]/3

#function to calculate grade
def calculate_grade(average):
  if average >=90:
    return "A+"
  elif average >=80:
    return "A"
  elif average >=70:
    return "B"
  elif average >=60:
    return "c"
  elif average >=50:
    return "D"
  else:
    return "F"

#apply grade calculation 
data ["Grade"]=
data ["Avearge"].apply(calculate_grade)

#Display results
print("\nSTUDENT MARKS ANALYSIS")
print("----------------------")
print(data)

#find the highest scorer
top_student = data.loc[data["Total"].idxmax()]

print("\nTop Scrorer:")
print("Name:",top_student["Name"])
print("Total Marks:",top_student["Total"])
print("Average:",round(top_student["Average"],2))
print("Grade:",top_student["Grade"])
