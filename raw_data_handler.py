import os
import pandas as pd

data_path = os.path.join(os.getcwd(), "raw_data")
print(data_path)

def merge_data(class_name, final_csv_name, raw_data_dir = data_path):
    df_list = []
    # Find all .csv files in this class folder
    for fname in os.listdir(data_path):
        if not fname.endswith(".csv"):
            continue

        csv_path = os.path.join(data_path, fname)

        # 3a. Read the CSV into a pandas DataFrame
        df = pd.read_csv(csv_path, delimiter=",")

        df_list.append(df)

    # Inner join on elapsed time column
    final_df = pd.merge(*df_list, on='elapsed (s)', how='inner')

    final_path = os.path.join(os.getcwd(), f"data/{class_name}/{final_csv_name}.csv")
    final_df.to_csv(final_path, index=False)

    # return final_df


merge_data('class_U', 'data_U_17')