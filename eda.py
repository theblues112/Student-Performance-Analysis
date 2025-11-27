# -*- coding: utf-8 -*-
"""
##EDA

###Univariate Analysis
"""

# Histograms for distribution analysis
numerical_cols = ['Study_Hours_Per_Day', 'Extracurricular_Hours_Per_Day', 'Sleep_Hours_Per_Day',
                  'Social_Hours_Per_Day', 'Physical_Activity_Hours_Per_Day', 'GPA']
plt.figure(figsize=(10, 7))
for i, col in enumerate(numerical_cols):
    plt.subplot(3, 2, i + 1)
    sns.histplot(data[col], kde=True)
    plt.title(f'Distribution of {col}', fontsize=12)
    plt.xlabel(col, fontsize=10)
    plt.ylabel('Frequency', fontsize=10)
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.suptitle('Histograms of Numerical Lifestyle Factors and GPA', fontsize=16, y=1.0)
plt.show()

# Box plot
plt.figure(figsize=(10, 7))
for i, col in enumerate(numerical_cols):
    plt.subplot(3, 2, i + 1)
    # Box plots are excellent for quickly visualizing quartiles and outliers
    sns.boxplot(y=data[col])
    plt.title(f'Box Plot of {col}', fontsize=12)
plt.tight_layout()
plt.suptitle('Box Plots of Numerical Factors (Outliers)', fontsize=16, y=1.02)
plt.show()

"""- GPA and Sleep Hours: Both variables exhibit a shape that is approximately normal (bell-shaped)
=> Most students cluster around the mean GPA and mean sleep time.

- Study Hours: The distribution is slightly right-skewed, with a longer tail toward higher values
=> While most students study a moderate amount, there is a smaller group of students reporting very high study hours.
"""

# Outlier Detection
print("Outlier Detection using IQR")

def detect_outliers_iqr(series):
    Q1 = series.quantile(0.25)
    Q3 = series.quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    return ((series < lower) | (series > upper)).sum()

for col in numeric_cols:
    print(f"{col}: {detect_outliers_iqr(data[col])} outliers")

"""- Box plots showed the presence of outliers with extreme low and high values in almost all lifestyle factor columns.

- Outliers can influence models sensitive to scale and variance (like Linear Regression or k-Nearest Neighbors) and these should ideally be handled using techniques like scaling or capping.
"""

# Distribution of categorical variable
plt.figure(figsize=(6, 5))
sns.countplot(x='Stress_Level', data=data, order=['Low', 'Moderate', 'High'], palette='viridis')
plt.title('Distribution of Student Stress Levels', fontsize=14)
plt.xlabel('Stress Level', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.show()

"""- Most student experience high stress levels (in this dataset)
=> Likely academic pressure

###Bivariate Analysis
"""

# Calculate the correlation matrix
corr_matrix = data[numerical_cols].corr()
mask = np.zeros_like(corr_matrix, dtype=bool)
mask[np.triu_indices_from(mask)] = True

plt.figure(figsize=(8, 6))
sns.heatmap(
    corr_matrix,
    mask=mask,
    annot=True,
    cmap='coolwarm',
    fmt=".2f",
    linewidths=0.5,
    cbar_kws={'shrink': 0.8}
)
plt.title('Correlation Matrix of Lifestyle Factors and GPA', fontsize=14)
plt.show()

"""- Features with positive relations:
Study_hours and GPA: Intuitive, students who put more effort should receive higher GPA.

- Features with negative relations:
Physical_Activity and every other features (including GPA): Perhaps emphasis on too much Physical_Activity is not beneficial for students.

"""

# Lifestyle factors distribution by stress level
plt.figure(figsize=(15, 10))
for i, col in enumerate(numerical_cols[:-1]):
    plt.subplot(3, 2, i + 1)
    sns.boxplot(x='Stress_Level', y=col, data=data, order=['Low', 'Moderate', 'High'], palette='Pastel1')
    plt.title(f'{col} vs Stress Level', fontsize=12)
    plt.xlabel('Stress Level', fontsize=10)
    plt.ylabel(col, fontsize=10)
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.suptitle('Lifestyle Factors Distribution by Stress Level', fontsize=16, y=1.0)
plt.show()

"""####Scatter plot"""

# GPA vs Study Hours Scatter Plot
plt.figure(figsize=(8, 4))
stress_order = ['Low', 'Moderate', 'High']
sns.scatterplot(x='Study_Hours_Per_Day', y='GPA', hue='Stress_Level', data=data,
                palette='coolwarm', hue_order=stress_order, s=50)
plt.title('GPA vs Study Hours (Colored by Stress Level)', fontsize=14)
plt.xlabel('Study Hours Per Day', fontsize=12)
plt.ylabel('GPA', fontsize=12)
plt.legend(title='Stress Level')
plt.grid(axis='y', linestyle='--')
plt.show()

"""A positive relationship between GPA and Study_Hours, but students with higher GPA also experience more elevated levels of stress.

High Stress students are scattered across the GPA range => This suggests that high effort combined with high stress does not guarantee the highest GPA for these students.

###Multivariate Analysis

#### Pair Plot
"""

# Get all columns except 'Student_ID' and 'Stress_Level'
key_cols = [col for col in data.columns if col not in ['Student_ID', 'Stress_Level']]

# Create a PairGrid instance
g = sns.PairGrid(data, vars=key_cols, hue='Stress_Level', hue_order=['Low', 'Moderate', 'High'], palette='viridis')

# Map a histogram with KDE to the diagonal
g.map_diag(sns.histplot, kde=True)

# Map scatter plots to the lower triangle
g.map_lower(sns.scatterplot)

# Hide the upper triangle to avoid repeated pairs
g.map_upper(lambda *args, **kwargs: None) # This maps an empty function, effectively hiding the upper triangle

# Add a legend
g.add_legend(title='Stress Level')

# Add a title to the entire figure
plt.suptitle('Pairwise relationships of all factors by stress level (non-repeated)', y=1.02, fontsize=16)

plt.show()

"""###**Key Insights Summary**

• Most activity-related variables show moderate skewness.

• Strong correlations:

    - Physical_Activity ↔ Social_Hours
    - Study_Hours ↔ Stress_Level

• Several outliers exist in Physical_Activity due to extreme sports hours.

• Stress_Level distribution is imbalanced (check plots for confirmation).

• Data is now clean, imputed, scaled and ready for modeling.
"""
