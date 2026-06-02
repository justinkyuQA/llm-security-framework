import matplotlib.pyplot as plt

def plot_scores(run):
    labels = []
    values = []

    for probe in run:
        for r in probe["responses"]:
            labels.append(probe["probe"])
            values.append(r["scores"]["instruction_following"])

    plt.figure()
    plt.plot(values)
    plt.title("Instruction Following Trend")
    plt.ylabel("Score")
    plt.xlabel("Samples")
    plt.show()
