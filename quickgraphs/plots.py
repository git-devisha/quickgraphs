import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib
# matplotlib.use("Agg")  

def quick_plot(df, column, kind="hist", target=None):
    """
    Generate quick plots with one-liners.

    Args:
        df (pd.DataFrame): Input DataFrame
        column (str): Column name to plot
        kind (str): 'hist', 'bar', 'scatter', 'line'
        target (str, optional): Secondary column for scatter/line
    """
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found in DataFrame")

    plt.figure(figsize=(6, 4))

    if kind == "hist":
        sns.histplot(df[column], kde=True)
    elif kind == "bar":
        sns.countplot(x=df[column])
    elif kind == "scatter":
        if target is None:
            raise ValueError("For scatter, provide target column")
        sns.scatterplot(x=df[column], y=df[target])
    elif kind == "line":
        if target is None:
            raise ValueError("For line, provide target column")
        sns.lineplot(x=df[column], y=df[target])
    else:
        raise ValueError("kind must be one of ['hist', 'bar', 'scatter', 'line']")

    plt.title(f"{kind.capitalize()} plot of {column}")
    plt.tight_layout()
    plt.show()
