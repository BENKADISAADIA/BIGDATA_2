# ==========================================
# تحليل بيانات Global Terrorism Database
# ==========================================

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# -------------------------
# 1️⃣ قراءة البيانات
# -------------------------
file_path = r"D:\globalterrorismdb_0718dist.csv"
df = pd.read_csv(file_path, encoding="latin1", low_memory=False)

print("أول 5 أسطر من البيانات:")
print(df.head())
print("شكل البيانات:", df.shape)

# -------------------------
# 2️⃣ تنظيف البيانات
# -------------------------
# استبدال -9 بالقيم الفارغة
df.replace(-9, pd.NA, inplace=True)

# حذف الصفوف الفارغة في الأعمدة المهمة
df = df.dropna(subset=["iyear", "country_txt", "attacktype1_txt"])

# حذف الصفوف المكررة
df = df.drop_duplicates()

print("تم تنظيف البيانات ✅")

# -------------------------
# 3️⃣ تحليل البيانات
# -------------------------
# عدد الهجمات حسب السنة
attacks_per_year = df.groupby("iyear").size()
print("\nعدد الهجمات حسب السنة:")
print(attacks_per_year)

# أكثر الدول تعرضًا للهجمات
top_countries = df["country_txt"].value_counts().head(10)
print("\nأكثر 10 دول تعرضًا للهجمات:")
print(top_countries)

# مجموع الضحايا
total_killed = df["nkill"].sum()
total_wounded = df["nwound"].sum()
print("\nمجموع الضحايا:")
print("Total killed:", total_killed)
print("Total wounded:", total_wounded)

# -------------------------
# 4️⃣ نموذج تعلم آلة (Random Forest)
# -------------------------
# اختيار الأعمدة المهمة
data_ml = df[["iyear", "nkill", "nwound", "attacktype1"]].dropna()

X = data_ml[["iyear", "nkill", "nwound"]]
y = data_ml["attacktype1"]

# تقسيم البيانات إلى تدريب واختبار
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# تدريب النموذج
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# اختبار النموذج
predictions = model.predict(X_test)
print("\nأمثلة على التنبؤات (10 صفوف أولى):")
print(predictions[:10])

# -------------------------
# 5️⃣ حفظ البيانات بعد التنظيف
# -------------------------
output_file = "clean_terrorism_data.csv"
df.to_csv(output_file, index=False)
print(f"\nتم حفظ البيانات النظيفة في الملف: {output_file}")

# -------------------------
# ✅ جاهز للاستخدام في Power BI
# -------------------------
