import pandas as pd
import numpy as np
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# ===================== 任务一：数据加载与清洗 =====================
# 垃圾短信数据集通常使用 latin-1 编码
df = pd.read_csv('data/spam.csv', encoding='latin-1')

# 提示：如果你的 csv 列名不是 v1, v2，请根据实际情况修改
# 假设 v1 是标签 (ham/spam), v2 是短信内容
df = df[['v1', 'v2']] 

# 1. 标签编码
df['label'] = df['v1'].map({'ham': 0, 'spam': 1})

# 2. 统一文本格式：正则清洗
def clean_text(text):
    if not isinstance(text, str): return "" # 防止 NaN 导致的 float 报错
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text.lower()

df['clean_text'] = df['v2'].apply(clean_text)

# ===================== 任务二：构建词袋模型 =====================
# 1. 数据集切分 (80% 训练, 20% 测试)
X_train, X_test, y_train, y_test = train_test_split(
    df['clean_text'], df['label'], test_size=0.2, random_state=42, stratify=df['label']
)

# 2. 特征提取：CountVectorizer (开启英文停用词)
# 思考：过滤 "I", "to" 等词能突出 "win", "free" 等具有高辨识度的垃圾特征
vectorizer = CountVectorizer(stop_words='english')
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# ===================== 任务三：朴素贝叶斯模型训练 =====================
# 实例化多项式朴素贝叶斯，设置 alpha=1.0 (拉普拉斯平滑)
model = MultinomialNB(alpha=1.0)
model.fit(X_train_vec, y_train)

# ===================== 任务四：多维评估模型 =====================
y_pred = model.predict(X_test_vec)

print(f"【模型准确率】: {accuracy_score(y_test, y_pred):.4f}")
print("\n【分类报告】:")
print(classification_report(y_test, y_pred, target_names=['正常(ham)', '垃圾(spam)']))

# 绘制混淆矩阵
plt.figure(figsize=(6, 5))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=['预测正常', '预测垃圾'], 
            yticklabels=['实际正常', '实际垃圾'])
plt.title('垃圾短信分类混淆矩阵')
plt.show()

# ===================== 任务五：实战模拟 =====================
sample_text = "CONGRATULATIONS! You've won a $1000 Walmart gift card. Click here to claim your prize now!"
# 清洗并向量化
sample_vec = vectorizer.transform([clean_text(sample_text)])
prediction = model.predict(sample_vec)

print("-" * 30)
print(f"模拟短信预测结果: {'垃圾短信 (SPAM)' if prediction[0] == 1 else '正常短信 (HAM)'}")