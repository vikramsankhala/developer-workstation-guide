from scipy.cluster.hierarchy import linkage, fcluster
print(fcluster(linkage([[1,1],[1.1,0.9],[5,5],[5.2,4.9]],"average"),2,criterion="maxclust"))
