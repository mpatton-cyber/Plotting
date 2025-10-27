def make_hist(counts, n_bins):
    plt.hist(counts, bins=n_bins)
    plt.title("My Histogram")
    plt.show()

def make_bar (keys, values):
    plt.bar(keys, values)
    plt.title("Letters in Brontosaurus")
    plt.show()
