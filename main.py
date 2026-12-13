#supplier quality analyzer

print("supplier quality analyzer")

#this function calculates the percentage of defective parts

def calculate_defect_rate(total, defective):
	return (defective / total) * 100

#test the function using supplier inspection data

results = calculate_defect_rate(1200, 36)

#Display the calculated defect rate

print(f"defect rate is: {results:.1f}%")
