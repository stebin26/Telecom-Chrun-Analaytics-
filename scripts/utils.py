import pandas as pd


def load_dataset(file_path):
    """
    Load CSV dataset
    """
    return pd.read_csv(file_path)


def dataset_shape(df):
    """
    Return dataset shape
    """
    return df.shape


def missing_values(df):
    """
    Return missing values count
    """
    return df.isnull().sum()


def duplicate_count(df):
    """
    Return duplicate rows count
    """
    return df.duplicated().sum()


def column_info(df):
    """
    Return dataset column information
    """
    return df.info()


def statistical_summary(df):
    """
    Return statistical summary
    """
    return df.describe()