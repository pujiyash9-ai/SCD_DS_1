import matplotlib.pyplot as plt

# Example data
# Categorical variable: Gender Distribution
genders = ['Male', 'Female', 'Other']
gender_counts = [120, 110, 7]

# Continuous variable: Age Distribution
ages = [23, 45, 56, 22, 34, 55, 43, 44, 59, 37, 32, 21, 35, 49, 40, 30, 22, 27, 46, 55, 27,
        56, 24, 33, 48, 29, 42, 36, 38, 50, 53, 25, 39, 28, 41, 31, 47, 60, 52, 26, 54]

fig, axs = plt.subplots(1, 2, figsize=(12, 5))

# Bar chart for categorical variable (Gender)
axs[0].bar(genders, gender_counts, color=['blue', 'pink', 'green'])
axs[0].set_xlabel('Gender')
axs[0].set_ylabel('Count')
axs[0].set_title('Gender Distribution')

# Histogram for continuous variable (Age)
axs[1].hist(ages, bins=8, color='skyblue', edgecolor='black')
axs[1].set_xlabel('Age')
axs[1].set_ylabel('Frequency')
axs[1].set_title('Age Distribution')

plt.tight_layout()
plt.show()