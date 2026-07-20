from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def _save_figure(path: Path):

    path.parent.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(path, dpi=300)
    plt.close()


def plot_target_distribution(df, target, output='', save_figure: bool = True):

    plt.figure(figsize=(7,5))

    sns.countplot(data=df, x=target)

    plt.title("Target Distribution")

    if save_figure:
        _save_figure(output)


def plot_histogram(df, column, output='', save_figure: bool = True):

    plt.figure(figsize=(7,5))

    sns.histplot(df[column], kde=True)

    plt.title(column)

    if save_figure:
        _save_figure(output)


def plot_boxplot(df, column, output='', save_figure: bool = True):

    plt.figure(figsize=(7,5))

    sns.boxplot(y=df[column])

    plt.title(column)

    if save_figure:
        _save_figure(output)


def plot_heatmap(df, output='', save_figure: bool = True):

    plt.figure(figsize=(10,8))

    sns.heatmap(
        df.select_dtypes(include="number").corr(),
        annot=True,
        cmap="coolwarm"
    )

    plt.title("Correlation Heatmap")

    if save_figure:
        _save_figure(output)


def plot_categorical(df, column, output='', save_figure: bool = True):

    plt.figure(figsize=(7,5))

    sns.countplot(data=df, x=column)

    plt.xticks(rotation=30)

    plt.title(column)

    if save_figure:
        _save_figure(output)