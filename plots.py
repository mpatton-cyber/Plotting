import matplotlib.pyplot as plt
data =[4,5,8,3,7,6,5,2,4,7,8,]
plt.hist(data, bins=7)
plt.ylabel('counts')
plt.title("Numbers")
plt.show()

word='brontosaurus'
d={}
for letter in word:
    d[letter]=d.get(letter,0)+1
plt.bar(list(d.keys()), d.values())
plt.show()
