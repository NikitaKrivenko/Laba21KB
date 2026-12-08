import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def matplotlib_demo():
    plt.plot([1, 2, 3, 4], [1, 4, 9, 16])
    plt.title("Lab 4")
    plt.savefig("plot.png")
    plt.close()
    print("[matplotlib] графік збережено в plot.png")