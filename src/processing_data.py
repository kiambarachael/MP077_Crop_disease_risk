import csv

def load_data():
    """This gets data from the csv file with crop disease risk information and returns it as a list"""
    data = []
    with open("data/crop_disease_risk_data.csv", "r",newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            data.append(row)
    return data
def validate_data(data):
    """This checks for missing values and inavalid values too"""
    required_columns = ["humidity", "temperature", "rainfall", "risk_level"]

    if not data:
        return False # data is an empty list so not reverses the true to false

    for row in data:
        for column in required_columns:
            if column not in row or row[column] == "":
                return False
    return True
    try:
        humidity = float(row["humidity"])
        temperature = float(row["temperature"])
        rainfall = float(row["rainfall"])
    except ValueError:
        return False # This prevents crashing ,so if a value is not a float is entered an error is displayed

    if not 0 <= humidity <= 100:
        return False
    if not 0 <= temperature <= 40:
        return False
    if not 0 <= rainfall <= 90:
        return False # This checks if they are within the ranges
    if row["risk_level"] not in ["High", "Low"]:
        return False # This checks if the risk level is either high or low
    return True
def main():
    """Here loading and validation happens once more"""
    filename = "data/crop_disease_risk_data.csv"
    data = load_data(filename)

    if validate_data(data):
        print("Valid dataset")
    else:
        print("Invalid dataset")

if __name__ == "__main__":
    main()