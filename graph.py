import matplotlib.pyplot as plt

# Languages tested
languages = ["English", "Hindi", "Tamil", "Telugu", "Malayalam"]

# Measured transcription times (seconds)
transcription_time = [2.52, 2.63, 3.44, 3.42, 5.37]

# Create figure
plt.figure(figsize=(8,5))

# Create bar chart
bars = plt.bar(languages, transcription_time)

# Add labels and title
plt.xlabel("Languages")
plt.ylabel("Transcription Time (seconds)")
plt.title("Average Transcription Latency Across Supported Languages")

# Add value labels on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2,
             height + 0.05,
             f"{height:.2f}",
             ha='center',
             va='bottom')

# Improve layout
plt.tight_layout()

# Save high-quality figure
plt.savefig("transcription_latency.png", dpi=300, bbox_inches="tight")

# Show graph
plt.show()