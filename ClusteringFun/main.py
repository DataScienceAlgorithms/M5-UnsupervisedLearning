
import random
import numpy as np

header = ["height(cm)", "weight(kg)"]

X_train = [
    [158, 58], # "M"
    [158, 59], # "M"
    [158, 63], # "M"
    [160, 59], # "M"
    [160, 60], # "M"
    [163, 60], # "M"
    [163, 61], # "M"
    [160, 64], # "L"
    [163, 64], # "L"
    [165, 61], # "L"
    [165, 62], # "L"
    [165, 65], # "L"
    [168, 62], # "L"
    [168, 63], # "L"
    [168, 66], # "L"
    [170, 63], # "L"
    [170, 64], # "L"
    [170, 68]  # "L"
]


# Min-max normalization
def normalize_data(table):
    normalized_table = [row.copy() for row in table]

    num_features = len(table[0])

    for j in range(num_features):
        column = [row[j] for row in table]

        min_val = min(column)
        max_val = max(column)

        for i in range(len(table)):
            normalized_table[i][j] = (
                (table[i][j] - min_val) /
                (max_val - min_val)
            )

    return normalized_table


# Euclidean distance
def compute_euclidean_distance(v1, v2):
    return np.sqrt(sum([(v1[i] - v2[i]) ** 2 for i in range(len(v1))]))


def compute_cluster_centroids(table, k):
    # TODO:
    # 1. Collect the instances belonging to each cluster.
    # 2. Calculate the mean of each feature independently.
    # 3. Return a list of k cluster centroids.
    #
    # Note: The last column stores the cluster number.
    # Do not include it when calculating the centroid.

    pass


def find_nearest_cluster(instance, centroids):
    # TODO:
    # 1. Calculate the Euclidean distance between the
    #    instance and each centroid.
    # 2. Find the minimum distance.
    # 3. Return the corresponding cluster number.
    #
    # Note: Exclude the last column of the instance
    # when calculating distances.

    pass


def check_clusters_moved(old_centroids, new_centroids):
    # TODO:
    # Return True if the centroids have changed.
    # Otherwise, return False.

    pass


# K-means clustering algorithm
# 1. Pick a value of k.
# 2. Randomly select k instances as initial centroids.
# 3. Assign each instance to the cluster with the nearest centroid.
# 4. Recalculate the centroids.
# 5. Repeat steps 3-4 until the centroids no longer move.

def perform_k_means_clustering(table, k):

    # Add a column to store each instance's cluster number.
    # Initially, no instance is assigned to a cluster.
    table = [row.copy() + [None] for row in table]

    # Step 2: Randomly select k initial centroids
    random_instances = random.sample(table, k)

    # Extract feature values, excluding the cluster column
    cluster_centers = [instance[:-1] for instance in random_instances]

    print("Initial cluster centers:", cluster_centers)

    # Step 3: Assign each instance to its nearest centroid
    # TODO: Use find_nearest_cluster() and update
    # the last column of each instance.

    # Step 4: Recalculate the centroids
    # TODO: Use compute_cluster_centroids().

    # Step 5: Check whether the centroids have moved
    # TODO: Use check_clusters_moved().

    # TODO: Use a while loop to repeat steps 3-4 until the centroids no longer move.
    # Remember to update cluster_centers in each iteration.

    # TODO: Return two lists:
    # 1. Cluster labels (one cluster number per instance,
    #    in the same order as the original dataset).
    # 2. Final cluster centers (k centroids).

    return [], []


# Step 0: Normalize the data before clustering
X_train_normalized = normalize_data(X_train)

# Set random seed for reproducible results
random.seed(0)

# Step 1: Select the number of clusters
k = 2

labels, cluster_centers = perform_k_means_clustering(
    X_train_normalized, k
)

print("labels:", labels)
print("cluster_centers:", cluster_centers)
