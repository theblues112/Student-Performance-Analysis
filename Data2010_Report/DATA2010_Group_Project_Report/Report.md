::: titlepage
**Project Report: GPA Predictor**

**Team 5**

Nguyen Anh Trung, Le Thao Vy,\
Tran Ho Chi Thanh, Ha Kien, Nguyen Tuan Minh

**GitHub Repository:**\
<https://github.com/whateverusernameisfine/Student-Performance-Analysis>
:::

# Introduction

## Problem Statement

Academic performance (GPA) is influenced by various factors beyond
attendance, including study habits, extracurriculars, sleep, social
life, and physical health. Understanding these correlations is vital for
optimizing student success and well-being.

## Objectives

1.  **Develop a GPA prediction model:** Forecast next semester's GPA
    using past performance and habits.

2.  **Identify key indicators:** Determine which early factors most
    impact future academic performance.

3.  **Support decision-making:** Offer insights and visualizations to
    help educators and students address underperformance.

4.  **Evaluate model performance:** Compare algorithms for accuracy,
    robustness, and fairness across different groups.

## Scope

-   **Data:** Utilizes previous semester's data, potentially including
    demographics.

-   **Modeling Techniques:** Employs Linear Regression (interpretable
    baseline) and Random Forest Regression (for complex relationships).

-   **Evaluation:** Assesses performance via Mean Absolute Error (MAE)
    and R-squared ($R^2$), using cross-validation to prevent
    overfitting.

-   **Limitations:** Predictions are limited to the current semester's
    GPA and depend on data quality.

-   **Deliverables:** Final predictive models, performance comparisons,
    feature importance analysis, and intervention recommendations.

## Data Overview

The Student Lifestyle Dataset comprises behavioral, educational, and
wellness variables to analyze lifestyle impacts on performance. It
enables predictive modeling, risk identification, and personalized
development plans.

**Key Variables:**

::: multicols
2

-   `Study_Hours_Per_Day`

-   `Sleep_Hours_Per_Day`

-   `Physical_Activity_Hours_Per_Day`

-   `Stress_Level` (Low, Medium, High)

-   `Social_Hours_Per_Day`

-   `GPA` (Previous semester)

-   `Extracurricular_Hours_Per_Day`
:::

## Purpose of the Dataset

The dataset aims to facilitate:

-   GPA forecasting and predictive modeling.

-   Analysis of lifestyle factors affecting achievement.

-   Early intervention strategies for at-risk students.

-   Exploratory research on habit-performance associations.

## Project Workflow

The project follows a comprehensive data science lifecycle as
illustrated in Figure [1](#fig:workflow){reference-type="ref"
reference="fig:workflow"}. The process begins with **Problem
Definition**, followed by **Data Understanding** to inspect structures
and types. **Data Preparation** involves cleaning, handling outliers,
and feature engineering.

We then proceed to **Exploratory Data Analysis (EDA)** to understand
distributions and correlations, which informs the **Modeling** phase
where data is split and algorithms are tuned. Finally, the models
undergo **Evaluation** based on specific metrics, culminating in the
deployment of a user-friendly **App UI** for real-time GPA prediction.

![Data Science Project Workflow and
Pipeline](workflow.png){#fig:workflow width="\\linewidth"}

# Data Science Questions

## Question 1: Which lifestyle habits most strongly influence student GPA?

**Introduction:** The first question focuses on identifying which daily
habits are most strongly linked to GPA. We examine whether increased
study hours, more sleep, physical activity, or social activities have
meaningful associations with academic performance. This question
primarily uses exploratory data analysis and correlation analysis.

**Approach:**

-   Plot histograms and boxplots of GPA and lifestyle variables.

-   Compute the correlation matrix for numerical features, including
    GPA.

-   Extract the correlation of each lifestyle factor with GPA and
    display it as a bar chart.

<figure id="fig:dist_variability">
<img src="download.png" />
<img src="download_1.png" />
<figcaption>Distributions and variability of numerical lifestyle factors
related to GPA.</figcaption>
</figure>

<figure id="fig:correlations">
<img src="download_2.png" />
<img src="download_3.png" />
<figcaption>Linear relationships between lifestyle variables and
GPA.</figcaption>
</figure>

**Analysis:** Key findings from the correlation analysis:

-   **Study_Hours_Per_Day** has a strong positive correlation with GPA.

-   Correlation $\approx$ +0.73, making it by far the most influential
    linear predictor.

-   **Stress_Level_Encoded** and **Physical_Activity_Hours_Per_Day**
    show moderate negative correlations with GPA.

-   Higher stress and more time spent on physical activity are
    associated with slightly lower GPA on average.

-   **Sleep_Hours_Per_Day**, **Extracurricular_Hours_Per_Day**, and\
    **Social_Hours_Per_Day** have very weak correlations with GPA (close
    to 0).

-   In this dataset, these factors do not show strong linear
    relationships with academic performance.

**Discussion:** This analysis suggests that study time is the primary
lifestyle variable associated with higher GPA in this dataset. However,
increasing study hours is not the only factor:

-   High stress levels and excessive physical activity show negative
    associations with GPA, indicating potential trade-offs between
    academic workload, physical activity, and mental pressure.

-   The weak correlations for sleep and social time do not mean they are
    unimportant; they may still influence performance in non-linear ways
    or interact with other variables.

-   Because of the dataset limitations and cross-sectional design, we
    emphasise that these are correlations, not causal effects.
    Nevertheless, the results give a first quantitative answer to which
    lifestyle factors matter most for GPA in this sample.

## Question 2: Can student GPA be accurately predicted using daily lifestyle behaviours?

**Introduction:** The second question evaluates whether lifestyle data
can be used to build a predictive model of GPA, and compares three
models:

-   Linear Regression

-   Random Forest Regressor

-   XGBoost Regressor

The goal is not only to achieve low prediction error, but also to
understand whether more complex models significantly outperform a simple
linear baseline.

**Approach:**

-   Use the six engineered features as predictors and GPA as the target.

-   Perform an 80/20 train--test split with random_state = 42.

-   Train three models on the training set.

-   Evaluate each model on the test set using MAE and $R^2$.

-   For the tree-based models, visualise Actual vs Predicted GPA.

**Analysis:** From the code outputs:

-   **Linear Regression:** MAE $\approx$ 0.165, $R^2 \approx$ 0.547

-   **Random Forest Regressor:** MAE $\approx$ 0.183, $R^2 \approx$
    0.448

-   **XGBoost Regressor:** MAE $\approx$ 0.187, $R^2 \approx$ 0.399

Surprisingly, the simplest model (Linear Regression) achieves the best
performance, with the lowest MAE and the highest $R^2$. Both tree-based
models underperform the linear baseline on this dataset.

<figure>
<img src="download (4).png" />
<p>The Actual vs Predicted plot for Random Forest shows a moderate
alignment between predicted and actual GPA values, however:</p>
<ul>
<li><p>The spread around the line indicates noticeable prediction
error.</p></li>
<li><p>The model tends to underpredict higher GPAs and overpredict lower
GPAs.</p></li>
</ul>
<p>This confirms that Random Forest captures some relationships in the
data but does not achieve high predictive accuracy for this dataset.</p>
<figcaption>Actual vs Predicted GPA (Random Forest)</figcaption>
</figure>

<figure>
<img src="download (5).png" />
<p>The Actual vs Predicted plot for XGBoost shows that most points
follow the general direction of the 45-degree line but with a noticeable
spread:</p>
<ul>
<li><p>The model tends to overpredict lower GPAs and underpredict higher
GPAs, pulling extreme values towards the average.</p></li>
<li><p>High-GPA observations are harder to predict accurately, likely
because these outcomes depend on additional unobserved factors
(motivation, prior knowledge, etc.).</p></li>
</ul>
<figcaption>Actual vs Predicted GPA (XGBoost)</figcaption>
</figure>

**Discussion:** The moderate $R^2$ ($\approx$ 0.55) for Linear
Regression indicates that lifestyle variables explain around half of the
variance in GPA, which is reasonable given the limited feature set. The
fact that tree-based models do not outperform the linear model suggests:

-   The relationship between lifestyle factors and GPA is mostly linear
    in this dataset.

-   The dataset size may be too small for complex models like Random
    Forest and XGBoost to show clear advantages, and they may be
    slightly overfitting the training data.

In practice, Linear Regression is sufficient for interpretable and
reasonably accurate predictions, but all models still leave a
substantial amount of GPA variation unexplained.

## Question 3: How do study hours and stress level interact in shaping GPA outcomes?

**Introduction:** The third question focuses on interaction effects:
does stress change how effective study hours are? Students often
experience high stress when they study intensively, so it is important
to understand whether stress simply harms performance or whether the
relationship is more nuanced.

**Approach:**

-   Compare GPA distributions across Stress_Level using a boxplot of GPA
    by stress category.

-   Use XGBoost + SHAP to interpret feature contributions:

    -   SHAP summary plot to confirm that Study_Hours_Per_Day has the
        largest positive impact on GPA predictions.

    -   SHAP dependence plot for Study_Hours_Per_Day, coloured by\
        Stress_Level_Encoded, to visualise how stress modifies the
        effect of study hours.

<figure>
<img src="download (6).png" />
<p>Analysis:</p>
<ul>
<li><p>Students with moderate or high stress tend to have higher median
GPA compared to low-stress students.</p></li>
<li><p>High-stress students also show the widest GPA variation,
including both strong and weak performers.</p></li>
</ul>
<figcaption>GPA Distribution by Stress Level</figcaption>
</figure>

<figure>
<img src="download (7).png" style="width:100.0%" />
<p>From the SHAP analysis:</p>
<ul>
<li><p>Study_Hours_Per_Day has the largest positive SHAP values,
confirming it as the most influential factor across the model.</p></li>
<li><p>Stress_Level_Encoded contributes negatively to predicted GPA:
higher stress tends to pull predictions down.</p></li>
</ul>
<figcaption>SHAP Feature Importance Summary</figcaption>
</figure>

<figure>
<img src="download (8).png" style="width:100.0%" />
<p>The SHAP dependence plot for study hours shows a clear positive
slope: more study hours increase predicted GPA overall. However, the
colour gradient (stress levels) indicates that:</p>
<ul>
<li><p>At the same study level, high stress reduces the positive impact
of study hours.</p></li>
<li><p>Low stress enhances the benefit of studying, especially at
moderate study durations.</p></li>
</ul>
<figcaption>SHAP Feature Importance Summary</figcaption>
</figure>

**Discussion:** These results paint a more nuanced picture than \"stress
is always bad\":

-   In this dataset, students with higher stress often have higher GPAs,
    likely because high stress is associated with heavier academic
    workload or more challenging courses.

-   However, the SHAP interaction suggests that excessive stress weakens
    the benefit of additional study hours. Students who manage to keep
    stress low appear to gain more from each extra hour of studying.

Therefore, the practical implication is not to increase stress, but to
balance study time with stress management. The dataset suggests that:

-   Consistent study habits are strongly linked to better GPA.

-   Managing stress can help students convert study effort into academic
    performance more effectively.

### Model Benchmark

  **Model**                **MAE $\downarrow$**   **$R^2$ $\uparrow$**   **Rank**
  ----------------------- ---------------------- ---------------------- ----------
  **Linear Regression**         **0.1645**             **0.5474**         **1**
  Random Forest                   0.1831                 0.4476             2
  XGBoost                         0.1866                 0.3987             3

  : Model Performance Benchmark

Based on the benchmarking results, Linear Regression achieved the
strongest performance, with the lowest MAE (0.1645) and highest $R^2$
(0.5474), indicating that the relationship between lifestyle habits and
GPA in this dataset is predominantly linear. Random Forest performed
moderately well but did not surpass Linear Regression. XGBoost, while a
powerful boosting model, showed the weakest performance among the three,
suggesting that the dataset does not benefit significantly from high
model complexity. Overall, Linear Regression is the most suitable model
for this prediction task.

# Conclusion

Across three data science questions, our analysis shows that:

1.  **Study hours are the dominant lifestyle factor associated with
    GPA.**

    -   Correlation analysis and SHAP values both confirm that
        Study_Hours_Per_Day is the strongest predictor, with a positive
        and approximately linear relationship to GPA.

2.  **Stress and physical activity show moderate negative associations
    with GPA.**

    -   Higher Stress_Level_Encoded and more
        Physical_Activity_Hours_Per_Day tend to be linked with slightly
        lower GPA, although the effects are weaker than those of study
        hours and should not be interpreted causally.

3.  **Lifestyle features allow moderately accurate GPA prediction.**

    -   A simple Linear Regression model achieves MAE $\approx$ 0.165
        and $R^2 \approx$ 0.55, outperforming more complex Random Forest
        and XGBoost models.

    -   This suggests that most of the explainable structure in the data
        is linear, and that additional complexity does not necessarily
        improve performance on this dataset.

4.  **Stress modifies, but does not fully determine, the effect of study
    hours.**

    -   SHAP dependence plots reveal that stress interacts with study
        time: high stress reduces the positive impact of study hours,
        while low stress enhances it.

    -   GPA distributions by stress level show that high stress is
        associated with both very high and very low performance.

Overall, the project demonstrates how EDA, predictive modelling, and
explainability tools can work together:

-   EDA identifies basic patterns and potential issues (outliers,
    imbalance).

-   Machine learning models quantify how much of GPA variation we can
    explain using lifestyle features.

-   SHAP provides interpretable insights into how individual features
    and their interactions influence predictions.

However, the models cannot capture all the complexity of academic
performance, and we emphasise the following limitations:

-   Missing key features (prior academic ability, course difficulty,
    personality, family background).

-   Self-reported data, potential bias, and limited generalisability.

-   Cross-sectional design, which prevents causal inference.

Future work could:

-   Incorporate additional features (e.g. cumulative GPA, major,
    attendance).

-   Use cross-validation and more systematic hyperparameter tuning.

-   Explore longitudinal data to study how lifestyle changes over time
    affect GPA.

# Lifecycle Reflection

In this project, we followed the main phases of the Data Science Life
Cycle:

1.  **Problem Definition:** We defined the problem as understanding and
    predicting GPA from lifestyle factors, and formulated three concrete
    data science questions around associations, predictive performance,
    and interactions between study hours and stress.

2.  **Data Acquisition and Understanding:** We obtained the
    student_lifestyle_dataset.csv provided by the course, inspected its
    structure, and explored distributions, missing values, and potential
    outliers using pandas and visualisations in matplotlib/seaborn.

3.  **Data Preparation:** We selected relevant features, encoded
    Stress_Level using LabelEncoder, and split the dataset into training
    and test sets. Outliers were retained to preserve data realism, but
    their impact was considered in the interpretation.

4.  **Modelling:** We implemented three supervised learning models
    (Linear Regression, Random Forest, XGBoost) using scikit-learn and
    xgboost, keeping model configurations reproducible with fixed random
    seeds.

5.  **Evaluation:** We compared models using MAE and $R^2$ and inspected
    actual vs predicted plots. Linear Regression achieved the best
    trade-off between simplicity and performance, explaining about half
    of the variance in GPA.

6.  **Insight:** Finally, we summarised key findings on the importance
    of study hours, the role of stress and physical activity, and the
    interaction between study time and stress, and translated them into
    practical recommendations for students.

Throughout the project, our understanding of the data evolved. Early EDA
suggested that study hours would be important, and the later model and
SHAP analysis confirmed this. At the same time, the moderate $R^2$
reminded us that GPA is influenced by many factors beyond lifestyle,
which we highlighted as a key limitation in our conclusions.

# Team Contribution Statement

## Member Roles & Responsibilities

**Nguyen Anh Trung - Interaction Logic & Analysis Integration**

-   Integrated statistical and analytical outputs (correlation results,
    ANOVA summaries, regression insights) into the Streamlit interface.

-   Designed the layout for the Analysis Insights section, ensuring
    users can visualize key findings interactively.

-   Implemented descriptive text, tooltips, and explanation blocks that
    guide users through the analytical results.

**Le Thao Vy - Model Deployment & Prediction Engine**

-   Integrated the three prediction models (Linear Regression, Random
    Forest, XGBoost) into the app.

-   Developed the backend prediction function that processes user inputs
    and returns GPA predictions in real time.

-   Implemented the model selection feature, allowing users to compare
    predictions across different models.

**Nguyen Tuan Minh - Interactive Dashboard & Data Exploration Tools**

-   Built the interactive EDA dashboard within the app, including
    histograms, boxplots, heatmaps, and scatterplots.

-   Added filtering options (e.g., by stress level or hour ranges) to
    allow users to explore patterns dynamically.

-   Ensured visualisations were clear, responsive, and consistent with
    the project's design style.

**Tran Ho Chi Thanh - Data Pipeline, Input Validation & Preprocessing**

-   Developed the data loading and preprocessing pipeline within the
    app, ensuring compatibility with uploaded CSV files.

-   Implemented input validation logic to prevent invalid entries (e.g.,
    negative hours, unrealistic values).

-   Ensured that all model-ready data transformations were consistent
    with the preprocessing steps used during training.

**Ha Kien - Visual Aesthetics & Interpretation Panels**

-   Designed and implemented the main visuals in the app, including
    feature importance plots and prediction comparison charts.

-   Created user-friendly interpretation panels that explain each visual
    and its relevance to GPA prediction.

-   Contributed to styling, color schemes, and overall UI polish to
    enhance user experience.

# Individual Reflections

## Ha Kien

In this project, I was in charge of the EDA part. I began by generating
histograms to explore variable distributions, quickly noticing skewness
that challenged simple statistical assumptions. Building the correlation
heatmap was another key step; interpreting it required going back to
earlier plots to distinguish real relationships from patterns caused by
outliers or uneven distributions. I also compared lifestyle factors
across stress categories using grouped visualizations, which highlighted
interactions that summary statistics could not capture. Checking and
ranking correlations with the target variable further reinforced the
importance of interpreting relationships carefully rather than relying
on numbers alone. For the bonus task, I was responsible for the app's
visuals and interpretation features. I designed the feature-importance
plots and prediction-vs-actual charts, and created interpretation panels
to clearly explain their relevance to GPA prediction. I also refined the
color schemes, layout, and overall aesthetic to make the interface more
intuitive and polished. Overall, this project taught me how to move from
raw data to meaningful insights and then translate those insights into
clear and user-friendly outputs. The EDA process strengthened my ability
to question assumptions, interpret visual patterns, and handle
real-world data issues. Meanwhile, the bonus task pushed me to think
about how analysis is communicated --- designing visuals and refining
the interface to make the results accessible for users. Together, these
experiences helped me develop the techniques about understanding the
data deeply, extracting insights responsibly, and presenting them in a
way that supports decision-making.

## Tran Ho Chi Thanh

Working on this data science group project gave me valuable experience
in applying the full data pipeline process to a real-world problem. My
main responsibilities centered on data collection, preprocessing, and
input validation. Although the dataset we used was mostly clean, I
refined it by checking for inconsistencies, unrealistic values, and
ensuring that the transformations used during training were applied
consistently within the app. I also implemented validation rules to
prevent invalid user inputs, which helped improve the reliability of the
final model.

In terms of collaboration, our group communication was sufficient, and
even though each member had clearly defined tasks, we supported each
other when issues arose. One challenge we faced was replacing our
initial dataset after realizing it was artificially generated, which
caused a slight delay.

Overall, I strengthened my data cleaning and research skills, gained
hands-on experience building a pipeline that handles uploaded CSVs, and
learned how important consistency is between training and deployment.
This project gave me more confidence in developing practical,
user-facing data science applications.

## Nguyen Tuan Minh

In this project, my responsibilities included the design and development
of the interactive interface for the EDA tool. Some of my tasks included
creating visualization graphs such as histograms, box graphs, heat
graphs, and scatter diagrams, and the ability to add filters to the
interface as well as optimized Ha Kien original code. More specifically,
filters for stress and time were incorporated into this project. It was
important to design all aspects of the interactive EDA interface for
this project.

My contributions complemented the strengths of the team by providing
interactivity to the analysis result and allowing easier exploration. It
is easier for myself to identify trends with this system and gain
insight into trends and data. Another important point was the capacity
to ensure the graph remained uncluttered and easy to view while
filtering. Some graphs tend to be saturated and may hamper system speed.
This issue was solved by simplifying certain aspects and exploring other
means until optimal system performance was achieved. After all, I was
able to learn skills with regard to visualization and design and learn
the significant aspects associated with design and functionality within
this project.

With regards to potential improvements, I consider active collaboration
between team members on interface and workflow design to be desirable.
On my personal initiative, I would like to start examining more advanced
solutions and apply more efficient and interactive dashboards.

## Le Thao Vy

In this project, my primary role was designing and implementing the
model deployment workflow, with a focus on integrating the three
prediction models: Linear Regression, Random Forest, and XGBoost, into a
unified application. I built the backend prediction engine that
processes user inputs, applies the selected model, and returns a
real-time GPA prediction. I also implemented the model-selection
feature, which allows users to switch between models and compare how
each algorithm interprets the same lifestyle data. This functionality
became one of the core interactive components of the app.

A significant challenge I encountered was ensuring that all models
produced consistent outputs despite differences in preprocessing
requirements and prediction scales. To address this, I standardised the
input pipeline and created a modular structure so each model could be
added or updated without affecting the rest of the system. Another
difficulty was dealing with unrealistic predictions when extreme values
were entered, which required adjusting the recommendation logic and
considering the impact of outliers on the training data.

Throughout this work, I strengthened my skills in model deployment,
function design, and API-style architecture inside a Streamlit
environment. I also learned how important it is to test every step, from
data flow to user interaction, to avoid compounding errors later in the
pipeline. Working in a team taught me how to communicate technical
issues clearly and how to align backend development with the visual and
analytical components built by others.

If I were to improve the project further, I would enhance validation
checks, automate more evaluation steps, and refine the recommendation
framework for greater reliability.

## Nguyen Anh Trung

This project was meaningful for me because it let me apply what I
learned in class to a real question about how student habits affect GPA.
My main role was the Analysis Phase, where I explored patterns, tested
relationships, and tried to understand what the data was actually
telling us. I used ANOVA, correlation analysis, and model interpretation
methods. While doing this, I realised that different techniques can give
different results, so I had to think more deeply instead of relying on
numbers alone.

I also contributed a lot to the Bonus Task. Our team built a Streamlit
app to help students see how lifestyle changes might influence their
GPA. I worked on connecting the analytical logic to the interface and
making the recommendations easy to understand. I wanted the app to feel
useful, not just technical, so I focused on clear explanations.

My work helped the team because the app relied heavily on correct
analysis and stable model behaviour. I tested model outputs, discussed
issues with the team, and helped refine the final design. I also
supported the report and slides by making sure the ideas flowed well.

I faced challenges with unrealistic model suggestions and keeping
everyone's code consistent, but I solved them through debugging,
redesigning parts of the engine, and communicating more with the team.

From this project, I learned more about model behaviour, teamwork, and
how to turn data into insights that people can actually use.

# References

-   Breiman, L. (2001). Random forests. *Machine Learning*, 45(1),
    5--32.\
    https://doi.org/10.1023/A:1010933404324

-   Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting
    system. *Proceedings of the 22nd ACM SIGKDD Conference*.

-   Pedregosa, F., Varoquaux, G., Gramfort, A., et al. (2011).
    Scikit-learn: Machine learning in Python. *Journal of Machine
    Learning Research*, 12, 2825--2830.

-   McKinney, W. (2010). Data structures for statistical computing in
    Python. *Proceedings of the Python in Science Conference*.

-   Streamlit Inc. (2023). Streamlit documentation.
    https://docs.streamlit.io

-   Wasserman, L. (2004). All of statistics: A concise course in
    statistical inference. Springer.

-   NumPy Developers. (2023). NumPy documentation. https://numpy.org

-   Plotly Technologies Inc. (2015). Plotly: Collaborative data science.
    https://plot.ly

# Bonus Task: Streamlit GPA Advisor Application

As part of the Bonus Task, our team designed and implemented an
interactive Streamlit web application that transforms the project's
analytical results into a practical decision-support tool for students.
This app allows users to explore how their daily lifestyle habits
influence their predicted GPA and provides personalised recommendations
for improvement.

## Purpose of the System

The goal of the app is to turn our statistical findings and
machine-learning models into something that students can actually use.
Instead of just reading charts or numbers, users can adjust their study
hours, sleep time, stress levels, and other habits to see how their
predicted GPA changes in real time.

## Key Features Implemented

-   **GPA Prediction Module:** Users input their daily habits, and the
    app predicts their GPA using three models: Linear Regression, Random
    Forest, and XGBoost.

-   **Target GPA Planner:** Students can choose a target GPA. The system
    compares their current predicted GPA with the target and shows how
    far they are from achieving it.

-   **Recommendation Engine (Joint Optimization):** We built a custom
    engine that searches for lifestyle changes across multiple habits at
    once. It filters unrealistic values, respects a 24-hour daily limit,
    and generates the most effective improvement plans.

-   **Visual Analytics Dashboard:** The app includes:

    -   GPA distribution plot

    -   Radar chart comparing user habits with dataset averages

    -   Feature importance diagrams

    -   Correlation heatmap for model insights

## Technical Implementation

The app integrates our data pipeline with trained models and exposes
them through an intuitive UI. We used Streamlit for deployment, Plotly
for visualisation, and scikit-learn plus XGBoost for prediction. Outlier
removal, encoding, and model training occur in cached functions to
improve performance.