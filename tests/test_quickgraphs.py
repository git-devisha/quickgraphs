# import pandas as pd
# from quickgraphs import quick_plot, correlation_heatmap, auto_eda

# def test_quick_plot_runs_without_error():
#     df = pd.DataFrame({"age": [22, 25, 30], "salary": [35000, 40000, 50000]})
#     quick_plot(df, column="age", kind="hist")

# def test_correlation_heatmap_runs_without_error():
#     df = pd.DataFrame({"a": [1, 2, 3], "b": [3, 4, 5]})
#     correlation_heatmap(df)

# def test_auto_eda_runs_without_error():
#     df = pd.DataFrame({
#         "age": [22, 25, 47],
#         "salary": [35000, 40000, 50000],
#         "department": ["HR", "Finance", "IT"]
#     })
#     auto_eda(df)


import pandas as pd
from quickgraphs import quick_plot, correlation_heatmap, auto_eda, violin_plot, box_plot, pairplot, pie_chart, line_plot, bar_plot, scatter_plot

def test_quick_plot_hist_runs():
    df = pd.DataFrame({"age": [22, 25, 30], "salary": [35000, 40000, 50000]})
    quick_plot(df, column="age", kind="hist")

def test_quick_plot_box_runs():
    df = pd.DataFrame({"age": [22, 25, 30], "salary": [35000, 40000, 50000]})
    quick_plot(df, column="salary", kind="box")

def test_quick_plot_violin_runs():
    df = pd.DataFrame({"age": [22, 25, 30], "salary": [35000, 40000, 50000]})
    quick_plot(df, column="salary", kind="violin")

def test_quick_plot_pairplot_runs():
    df = pd.DataFrame({
        "age": [22, 25, 30, 40],
        "salary": [35000, 40000, 50000, 60000],
        "experience": [1, 3, 5, 7]
    })
    quick_plot(df, kind="pairplot")  # no column needed for pairplot

def test_correlation_heatmap_runs_without_error():
    df = pd.DataFrame({"a": [1, 2, 3], "b": [3, 4, 5]})
    correlation_heatmap(df)

def test_auto_eda_runs_without_error():
    df = pd.DataFrame({
        "age": [22, 25, 47],
        "salary": [35000, 40000, 50000],
        "department": ["HR", "Finance", "IT"]
    })
    auto_eda(df)
