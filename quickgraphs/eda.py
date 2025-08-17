import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def correlation_heatmap(df):
    """Generate a correlation heatmap with annotations."""
    plt.figure(figsize=(8, 6))
    corr = df.corr(numeric_only=True)
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.show()


def line_plot(df, x, y, title="Line Plot"):
    plt.figure(figsize=(8, 5))
    plt.plot(df[x], df[y], marker='o')
    plt.title(title)
    plt.xlabel(x)
    plt.ylabel(y)
    plt.grid(True)
    plt.show()


def bar_plot(df, x, y, title="Bar Plot"):
    plt.figure(figsize=(8, 5))
    plt.bar(df[x], df[y], color='skyblue')
    plt.title(title)
    plt.xlabel(x)
    plt.ylabel(y)
    plt.show()


def scatter_plot(df, x, y, title="Scatter Plot"):
    plt.figure(figsize=(8, 5))
    plt.scatter(df[x], df[y], color='red')
    plt.title(title)
    plt.xlabel(x)
    plt.ylabel(y)
    plt.show()


def pie_chart(df, column, title="Pie Chart"):
    plt.figure(figsize=(6, 6))
    df[column].value_counts().plot.pie(
        autopct='%1.1f%%', startangle=90, cmap="viridis"
    )
    plt.title(title)
    plt.ylabel("")
    plt.show()


def auto_eda(df):
    """Perform quick EDA: summary stats, missing values, distributions, correlations."""
    print("\n===== Basic Info =====")
    print(df.info())

    print("\n===== Missing Values =====")
    print(df.isnull().sum())

    print("\n===== Summary Statistics =====")
    print(df.describe(include="all"))

    print("\n===== Correlation Heatmap =====")
    correlation_heatmap(df)

    # Pie charts for categorical columns
    for col in df.select_dtypes(include="object").columns:
        print(f"\n===== Pie Chart: {col} =====")
        pie_chart(df, column=col, title=f"Pie Chart of {col}")

    # If at least 2 numeric columns exist, plot comparisons
    numeric_cols = df.select_dtypes(include="number").columns
    if len(numeric_cols) >= 2:
        x, y = numeric_cols[:2]

        print(f"\n===== Line Plot ({x} vs {y}) =====")
        line_plot(df, x, y, title=f"Line Plot of {x} vs {y}")

        print(f"\n===== Bar Plot ({x} vs {y}) =====")
        bar_plot(df, x, y, title=f"Bar Plot of {x} vs {y}")

        print(f"\n===== Scatter Plot ({x} vs {y}) =====")
        scatter_plot(df, x, y, title=f"Scatter Plot of {x} vs {y}")

    # Distribution plots for all numeric columns
    for col in numeric_cols:
        plt.figure(figsize=(5, 3))
        sns.histplot(df[col], kde=True)
        plt.title(f"Distribution of {col}")
        plt.tight_layout()
        plt.show()
