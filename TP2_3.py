import dask.dataframe as dd
import time

file_path = r"D:\airline.csv.shuffle"

start_time = time.time()

df = dd.read_csv(
    file_path,
    assume_missing=True,
    encoding="latin1"
)

result = df.head()

end_time = time.time()

execution_time = end_time - start_time

print(result)
print("زمن التنفيذ:", round(execution_time, 2), "ثانية")