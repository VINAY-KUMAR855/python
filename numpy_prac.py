import numpy_prac as np

d = np.dtype([('name','S1'),('per',float)])
marks = np.array([('ramu',95.5),('hari',75.5),('raju',98.3)],dtype=d)
print(marks)


