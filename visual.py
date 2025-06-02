import matplotlib.pyplot as plt
from demographic_data_analyzer import calculate_demographic_data

data = calculate_demographic_data(print_data=False)

data['race_count'].plot(kind='bar')
plt.title("Race distribution")
plt.xlabel("Race")
plt.ylabel("Count")
plt.show()
