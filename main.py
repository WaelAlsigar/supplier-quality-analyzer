#supplier quality analyzer

print("Supplier Quality analyzer")

# Function 1: calculate defect rate
def calculate_defect_rate(total, defective):
	return (defective/total) * 100

# Fucntion 2: classify supplier quality
def classify_quality(defect_rate):

	if defect_rate < 2:
		return "Excellent"
	elif defect_rate < 4:
		return "Good"
	elif defect_rate < 6:
		return "Acceptable"
	else:
		return "Poor"

# Supplier inspection data

inspected = 1200
defective = 36

# calculate defect rate 

rate = calculate_defect_rate(inspected, defective)

# Classify quality 

classification = classify_quality(rate)

# Display results 

print(f"defect rate: {rate:.1f}%")
print(f"quality classification: {classification}")
