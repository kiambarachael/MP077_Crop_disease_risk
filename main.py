import numpy as np
import os

from src.processing_data import load_data, validate_data
from src.decision_stump import find_best_stump, evaluate_stump, get_threshold_accuracies
from src.plotting import plot_accuracy_graph

def main():
    """ This will run the production code"""
    filename = "data/crop_disease_risk_data.csv"
    data = load_data(filename)

    if not validate_data(data): # This validates the dataset to ensure that it is in the correct format.
        print("Invalid data format. Please check the dataset.")
        return
    else:
        print("Data loaded and validated successfully.")

    np.random.seed(64)

    indices = np.arange(len(data))
    np.random.shuffle(indices) # shuffles the indices of the dataset to ensure randomness in splitting the data.

    splitting_point = int(len(data) * 0.7) # 70% of the data will be used for training, and the remaining 30% will be used for testing.

    training_indices = indices[:splitting_point]
    testing_indices = indices[splitting_point:]

    training_data = [data[i] for i in training_indices]
    testing_data = [data[i] for i in testing_indices] #obtains testing and training data based on the shuffled indices.

    feature, threshold, comparison, accuracy = find_best_stump(training_data)
    thresholds, accuracies = get_threshold_accuracies(training_data, feature)

    plot_accuracy_graph(thresholds, accuracies)

    test_accuracy = evaluate_stump(testing_data, feature, threshold, comparison)

    print("\nBest Decision Stump:")
    print("Feature:", feature)
    print("Threshold:", threshold)
    print("Comparison:", comparison)
    print("Training Accuracy:", accuracy, "%")
    print("Testing Accuracy:", test_accuracy, "%")

    os.makedirs("the outputs", exist_ok=True)
    
    with open("the outputs/results.txt", "w") as file:
        file.write("Best Decision Stump\n")
        file.write(f"Best Feature: {feature}\n")
        file.write(f"BestThreshold: {threshold}\n")
        file.write(f"Comparison: {comparison}\n")
        file.write(f"Training Accuracy: {accuracy}%\n")
        file.write(f"Testing Accuracy: {test_accuracy}%\n")

    print("Results saved successfully.")

if __name__ == "__main__":
    main()