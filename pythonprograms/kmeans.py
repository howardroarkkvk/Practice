import numpy as np
from sklearn.cluster import KMeans

X = np.array([
    [1, 2],
    [2, 1],
    [3, 2],
    [8, 8],
    [9, 9],
    [8, 9]
])

kmeans = KMeans(n_clusters=2, random_state=0)
kmeans.fit(X)

print("Centers:\n", kmeans.cluster_centers_)
print("\nLabels:\n", kmeans.labels_)

print("\nDistances from each center:\n")
print(kmeans.transform(X))


from sklearn.metrics import silhouette_score

scores = []

for k in range(2, 5):
    model = KMeans(n_clusters=k, random_state=0)
    labels = model.fit_predict(X)


    score = silhouette_score(X, labels)
    scores.append(score)

print(scores)
