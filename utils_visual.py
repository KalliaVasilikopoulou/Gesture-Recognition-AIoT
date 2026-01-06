import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401 unused import


def plot_instance_time_domain(df: pd.DataFrame):
    """Visualizes the movement instance to a plot in time domain.

    Args:
        df: The DataFrame to be visualized in time domain.

    Returns:

    """
    df.plot(figsize=(20, 10), linewidth=2, fontsize=20).legend(fontsize=18)
    plt.xlabel('Sample', fontsize=20)
    plt.ylabel('Axes', fontsize=20)


def plot_instances_time_domain_for_class(dfs: list[pd.DataFrame], cls: str):#, charts_per_row: int):
    """Visualizes the movement instance to a plot in time domain.

    Args:
        df: The DataFrame to be visualized in time domain.

    Returns:

    """
    # cols = charts_per_row
    # rows = len(dfs) // cols + len(dfs) % cols

    cols = 2
    # rows = len(dfs) // cols + len(dfs) % cols
    fig, axes = plt.subplots(len(dfs), 2, figsize=(13, int(3.5*len(dfs))))
    for idx, df in enumerate(dfs):
        # r = idx // cols
        # c = idx % cols

        # Accelerometer
        axes[idx,0].set_title(cls + ": Session #" + str(idx+1) + "\nAccelerometer results", fontdict={"size":10})
        axes[idx,0].set_xlabel("Samples")
        axes[idx,0].set_ylabel("Acceleration (m/s²)")

        axes[idx,0].plot(df["acc_x"], label="acc_x")
        axes[idx,0].plot(df["acc_y"], label="acc_y")
        axes[idx,0].plot(df["acc_z"], label="acc_z")
    
        axes[idx,0].legend(fontsize=9)

        # Gyroscope
        axes[idx,1].set_title(cls + ": Session #" + str(idx+1) + "\nGyroscope results", fontdict={"size":10})
        axes[idx,1].set_xlabel("Samples")
        axes[idx,1].set_ylabel("Rotation (°/s)")

        axes[idx,1].plot(df["gyr_x"], label="gyr_x")
        axes[idx,1].plot(df["gyr_y"], label="gyr_y")
        axes[idx,1].plot(df["gyr_z"], label="gyr_z")

        axes[idx,1].legend(fontsize=9)


        # Adjust layout to prevent overlap
        plt.tight_layout()

    # sess_num +=1



def plot_instances_time_domain_for_class_numpy(arrays: list[pd.DataFrame], cls: str = "Uknown class"):#, charts_per_row: int):
    """Visualizes the movement instance to a plot in time domain.

    Args:
        arrays: The numpy arrays to be visualized in time domain.

    Returns:

    """
    # cols = charts_per_row
    # rows = len(dfs) // cols + len(dfs) % cols

    cols = 2
    # rows = len(dfs) // cols + len(dfs) % cols
    fig, axes = plt.subplots(len(arrays), 2, figsize=(13, int(3.5*len(arrays))))
    for idx, arr in enumerate(arrays):
        # r = idx // cols
        # c = idx % cols

        # print(arr[:,0][:10], '\n' , arr[:,1][:10])
        # exit()
        # Accelerometer
        axes[idx,0].set_title(cls + ": Session #" + str(idx+1) + "\nAccelerometer results", fontdict={"size":10})
        axes[idx,0].set_xlabel("Samples")
        axes[idx,0].set_ylabel("Acceleration (m/s²)")

        axes[idx,0].plot(arr[:,0], label="acc_x")
        axes[idx,0].plot(arr[:,1], label="acc_y")
        axes[idx,0].plot(arr[:,2], label="acc_z")
    
        axes[idx,0].legend(fontsize=9)

        # Gyroscope
        axes[idx,1].set_title(cls + ": Session #" + str(idx+1) + "\nGyroscope results", fontdict={"size":10})
        axes[idx,1].set_xlabel("Samples")
        axes[idx,1].set_ylabel("Rotation (°/s)")

        axes[idx,1].plot(arr[:,3], label="gyr_x")
        axes[idx,1].plot(arr[:,4], label="gyr_y")
        axes[idx,1].plot(arr[:,5], label="gyr_z")

        axes[idx,1].legend(fontsize=9)


        # Adjust layout to prevent overlap
        plt.tight_layout()

    # sess_num +=1


def plot_instance_3d(
        df: pd.DataFrame,
        axes_list: tuple = ("acc_x", "acc_y", "acc_z")
):
    """Plots a 3-axes DataFrame in 3D graph.

    Args:
        df: The DataFrame to be plotted in 3D.
        axes_list: Tuple with the 3-axis values. For gyroscope axes should
            be: ("gyr_x", "gyr_y", "gyr_z")

    Returns:

    """
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')

    # print the plot in 3D

    xs = df[axes_list[0]]
    ys = df[axes_list[1]]
    zs = df[axes_list[2]]

    ax.scatter(xs, ys, zs, color='green', s=50, alpha=0.6, edgecolors='w')

    ax.set_xlabel(axes_list[0])
    ax.set_ylabel(axes_list[1])
    ax.set_zlabel(axes_list[2])


def plot_np_instance(
        np_array: np.ndarray,
        columns_list: list
):
    """Plot NumPy instance using DataFrames (pandas). It first transforms the
        array into
    DataFrame with its corresponding columns naming, and then, it plots the
        DataFrame in time domain.

    Args:
        np_array: The NumPy array to be transformed.
        columns_list: The columns list that the DataFrame and the plot will
            have.

    Returns:

    """
    df = pd.DataFrame(np_array, columns=columns_list)
    df.plot(figsize=(20, 10), linewidth=2, fontsize=20)
    plt.xlabel('Sample', fontsize=20)
    plt.ylabel('Axes', fontsize=20)


def plot_heatmap(df: pd.DataFrame):
    """Visualizes the heatmap of the DataFrame's values.

    Args:
        df: A DataFrame.

    Returns:

    """
    plt.figure(figsize=(14, 6))
    sns.heatmap(df, cmap='plasma')


def plot_scatter_pca(
        df: pd.DataFrame,
        c_name: str,
        cmap_set: str = "plasma"
):
    """Visualizes the values of the component columns of the DataFrame
    according to its column that includes the labels.

    Args:
        df: The DataFrame that contains the transformed data after the PCA
            procedure.
        c_name: The name of the column that includes the labels.
        cmap_set: The format of the plot.

    Returns:

    """
    if len(df.columns) == 3:
        plt.style.use('classic')
        plt.figure(figsize=(16, 8))
        plt.scatter(df.iloc[:, 0], df.iloc[:, 1], c=df[c_name], cmap=cmap_set)
        plt.xlabel('First principal component')
        plt.ylabel('Second Principal Component')
    elif len(df.columns) == 4:
        plt.style.use('classic')
        fig = plt.figure(figsize=(16, 8))
        ax = fig.add_subplot(111, projection='3d')
        ax.scatter(df.iloc[:, 0], df.iloc[:, 1], df.iloc[:, 2], c=df[c_name], cmap=cmap_set)
        ax.set_xlabel('First principal component')
        ax.set_ylabel('Second Principal Component')
        ax.set_zlabel('Third Principal Component')
    else:
        print("The DataFrame has more than 4 columns.")


def plot_scatter_pca_with_legend(
        df: pd.DataFrame,
        labels,
        cmap_set: str = "plasma"
):
    """Visualizes PCA components with external labels.

    Args:
        df: PCA-transformed DataFrame.
        labels: Label array/Series (e.g., y_train).
        cmap_set: Colormap name.

    """
    import numpy as np
    labels = np.array(labels)
    unique_labels = np.unique(labels)
    colors = plt.get_cmap(cmap_set)(np.linspace(0, 1, len(unique_labels)))

    if df.shape[1] == 2:
        plt.style.use('classic')
        plt.figure(figsize=(16, 8))

        for i, ul in enumerate(unique_labels):
            idx = labels == ul
            plt.scatter(df.iloc[idx, 0], df.iloc[idx, 1], color=colors[i], label=str(ul))

        plt.xlabel('First Principal Component')
        plt.ylabel('Second Principal Component')
        plt.legend(title="Label")

    elif df.shape[1] == 3:
        from mpl_toolkits.mplot3d import Axes3D
        plt.style.use('classic')
        fig = plt.figure(figsize=(16, 8))
        ax = fig.add_subplot(111, projection='3d')

        for i, ul in enumerate(unique_labels):
            idx = labels == ul
            ax.scatter(df.iloc[idx, 0], df.iloc[idx, 1], df.iloc[idx, 2],
                       color=colors[i], label=str(ul))

        ax.set_xlabel('First Principal Component')
        ax.set_ylabel('Second Principal Component')
        ax.set_zlabel('Third Principal Component')
        ax.legend(title="Label")

    else:
        print("The DataFrame should contain 2 or 3 PCA components.")

