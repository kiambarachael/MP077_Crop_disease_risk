def predict(value,threshold,comparison):
    """ This predicts a low or high risk using a threshold"""
    if comparison == "greater":
        if value > threshold:
            return "High"
        else:
            return "Low"
    elif comparison == "less":
        if value < threshold:
            return "High"
        else:
            return "Low"

def calculate_accuracy(actual,predicted):
    """ The accuracy is obtained from the number of correct predictions divided by the actual value"""
    if len(actual) == 0:
        return 0
    correct_predictions = 0

    for i in range(len(actual)):
        if actual[i] == predicted[i]: # If number of items in actual are the same as in predicted.
            correct_predictions += 1
    accuracy = (correct_predictions / len(actual)) * 100
    return accuracy

def find_best_stump(data):
    """ This is what will search for the best feature and best threshold."""

    features = ["humidity","temperature","rainfall"]

    best_feature = None
    best_threshold = None
    best_comparison = None
    best_accuracy = -1

    for feature in features:
        values = []

        for row in data:
            values.append(float(row[feature]))

        thresholds = sorted(set(values))

    for threshold in thresholds:
        for comparison in ["greater", "less"]:
            predicted = []
            actual = []

        for row in data:
            value = float(row[feature])
            prediction = predict(value, threshold, comparison)

            predicted.append(prediction)
            actual.append(row["risk_level"])
        accuracy = calculate_accuracy(actual, predicted)

        if accuracy > best_accuracy:
            best_accuracy = accuracy
            best_feature = feature
            best_threshold = threshold
            best_comparison = comparison
        return best_feature, best_threshold, best_comparison, best_accuracy
def get_threshold_accuracies(data, feature):
    """Get the best accuracy at each threshold for the selected feature."""

    values = []

    for row in data:
        values.append(float(row[feature]))

    thresholds = sorted(set(values))
    accuracies = []

    for threshold in thresholds:
        best_accuracy = -1

        for comparison in ["greater", "less"]:
            predicted = []
            actual = []

            for row in data:
                value = float(row[feature])
                prediction = predict(value, threshold, comparison)

                predicted.append(prediction)
                actual.append(row["risk_level"])

            accuracy = calculate_accuracy(actual, predicted)

            if accuracy > best_accuracy:
                best_accuracy = accuracy

        accuracies.append(best_accuracy)

    return thresholds, accuracies



def evaluate_stump(data, feature, threshold, comparison):
    """ This will evaluate the learned rules on the test data and return the accuracy."""
    predicted = []
    actual = []

    for row in data:
        value = float(row[feature])
        prediction = predict(value, threshold, comparison)

        predicted.append(prediction)
        actual.append(row["risk_level"])

    accuracy = calculate_accuracy(actual, predicted)
    return accuracy