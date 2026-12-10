def profile_dataset(df):

    profile = {}

    # 1. Dataset dimensions
    profile["rows"] = len(df)
    profile["columns"] = len(df.columns)

    # 2. Column classification
    numerical_columns = df.select_dtypes(include="number").columns.tolist()

    categorical_columns = df.select_dtypes(
        include=["object", "str", "category"]
    ).columns.tolist()

    profile["numerical_columns"] = numerical_columns
    profile["categorical_columns"] = categorical_columns

    # 3. Missing values
    profile["missing_values"] = df.isnull().sum().to_dict()

    # 4. Duplicate records
    profile["duplicate_rows"] = int(df.duplicated().sum())

    # 5. Numerical statistics
    profile["numerical_summary"] = (
        df[numerical_columns].describe().to_dict() if numerical_columns else {}
    )

    # 6. Categorical statistics
    profile["categorical_summary"] = {
        column: df[column].nunique() for column in categorical_columns
    }

    return profile
