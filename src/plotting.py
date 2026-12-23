import matplotlib.pyplot as plt
import os

def plot_accuracy_graph(thresholds, accuracies,marker="o"):
    """ This function will plot a grapg for the accuracy against threshold for each feature."""
    os.makedirs("the outputs", exist_ok=True)

    plt.figure(figsize=(8, 5))
    plt.plot(thresholds, accuracies, marker="o")
    
    plt.title("Accuracy against Threshold")
    plt.xlabel("Threshold")
    plt.ylabel("Accuracy in %")
    plt.grid(True)
    plt.savefig("the outputs/accuracy_against_threshold.png")
    plt.show()
    