import dask.dataframe as dd
import time

input_file = r"D:\airline.csv.shuffle"
output_folder = r"D:\airline_compressed"

start = time.time()

df = dd.read_csv(
    input_file,
    encoding="latin1",
    assume_missing=True
)


df.to_csv(f"{output_folder}/part_*.csv.gz", compression="gzip")

end = time.time()

print("تم ضغط الملف بنجاح")
print("زمن التنفيذ:", end - start, "ثانية")