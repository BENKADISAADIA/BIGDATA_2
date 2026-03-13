import pandas as pd
import time

file_path = r"D:\airline.csv.shuffle"

chunk_size = 100000

start_time = time.time()

for chunk in pd.read_csv(
        file_path,
        chunksize=chunk_size,
        encoding="latin1"
):
    print(chunk.shape)

end_time = time.time()

execution_time = end_time - start_time

print("زمن التنفيذ:", round(execution_time, 2), "ثانية")