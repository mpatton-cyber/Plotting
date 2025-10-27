import matplotlib.pyplot as plt
def make_hist(counts, n_bins):
    plt.hist(counts, bins=n_bins)
    plt.title("My Histogram")
    plt.show()

data =[4,2,6,7,5,6,8,5,8,6,7]
n_bins=7
make_hist(data, n_bins)

def make_bar (keys, values):
    plt.bar(keys, values)
    plt.title("Letters in Brontosaurus")
    plt.show()
word="brontosaurus"
d={}
for letter in word:
    d[letter]=d.get(letter,0)+1
make_bar(list(d.keys()), d.values())
