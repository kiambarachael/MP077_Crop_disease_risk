import csv
import numpy as np

np.random.seed(64)  # It is so that the data can be reproduced

def generate_data():
    """ This generates random data records that add up to a total of 100 records"""
    data=[]

    for value in range(100):
        humidity = np.random.randint(0, 101)
        temperature = np.random.randint(0, 41)
        rainfall = np.random.randint(0, 91)

        if humidity > 80 or humidity < 30 or temperature > 30 or temperature < 15 or rainfall > 40 or rainfall < 10:
               risk_level = "High" 
        else:
                risk_level = "Low"
        data.append([humidity, temperature, rainfall, risk_level])
    return data

def save_data(data):
    """ This saves the generated data to the csv file"""
    with open("data/crop_disease_risk_data.csv","w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["humidity", "temperature", "rainfall", "risk_level"])
        writer.writerows(data)

def main():
    data = generate_data()
    save_data(data)

if __name__ == "__main__":
    main()
        
