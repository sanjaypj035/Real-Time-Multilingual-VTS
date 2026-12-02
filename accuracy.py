import matplotlib.pyplot as plt

languages = ["English", "Hindi","Malayalam","Tamil","Telugu"]
wer = [20.9, 38.6,52.7,38.9,38.8]

plt.plot(languages, wer, marker='o')
plt.xlabel("Languages")
plt.ylabel("WER (%)")
plt.title("Word Error Rate (WER) for evaluated languages")

plt.savefig("wer_graph.png")
plt.show()