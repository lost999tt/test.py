<div align="center"><a name="readme-top"></a>

<img src="./data/meow.gif" width="380" alt="趴在 Python 终端上摇尾巴的小橘猫，屏幕上写着 print('meow')" />

# [test.py · Python 学习笔记][repo]

Python、数据分析与深度学习学习笔记

**[笔记索引](#notes)**　·　[图表手记](#plots)　·　[深度学习](#torch)　·　[本地运行](#run)　·　[纠错反馈][issues]

[![Stars][stars-badge]][stars]
[![Forks][forks-badge]][forks]
[![Issues][issues-badge]][issues]
[![Last commit][commit-badge]][commits]

[![Python][python-badge]](./python编程基础/)
[![Jupyter][jupyter-badge]](./数据分析及可视化/)
[![PyTorch][torch-badge]](./深度学习/)
[![OpenCV][cv-badge]](./深度学习/openCV学习.ipynb)

</div>

<a name="notes"></a>

## 📚 笔记索引

Python 学习笔记与实验记录，涵盖编程基础、数据分析与可视化、机器学习、PyTorch 深度学习及 OpenCV。笔记以 Jupyter Notebook 为主，保留代码和运行结果。

**🐍 Python 基础**　 [容器与字符串](./python编程基础/Python容器与字符串速查.ipynb) · [面向对象](./python编程基础/面向对象编程.ipynb) · [文件与路径](./深度学习/os模块.ipynb)

**📐 数据处理**　 [NumPy](./数据分析及可视化/Numpy学习笔记.ipynb) · [pandas](./数据分析及可视化/Pandas学习.ipynb) · [日期与时间](./数据分析及可视化/数据分析.ipynb)

**🎨 数据可视化**　 [Matplotlib](./数据分析及可视化/Matplotlib.ipynb) · [Seaborn][seaborn] · [房地产市场分析](./数据分析及可视化/房地产市场分析.ipynb)

**🌱 机器学习**　 [算法笔记](./机器学习/机器学习.ipynb) · [分类练习](./数据分析及可视化/考试练习.ipynb) · [贷款审批决策树](./数据分析及可视化/实验报告.ipynb)

**📷 计算机视觉**　 [OpenCV 图像处理](./深度学习/openCV学习.ipynb) · [银行卡号识别](./深度学习/项目实战.ipynb)

<a name="plots"></a>

## ✏️ 图表手记

[![体重与鳍长的散点图和二维密度图](./data/penguin-sketch.png)][seaborn]

同一组数据，左边看每个样本，右边看它们聚在哪里。左图按性别分组，省略了缺少性别记录的样本。

<details>
<summary><kbd>基础绘图代码</kbd>　不含手绘样式 · <a href="./数据分析及可视化/seaborn学习.ipynb">原始笔记</a></summary>

```python
import matplotlib.pyplot as plt
import seaborn as sns

penguins = sns.load_dataset("penguins")
axes = dict(data=penguins, x="body_mass_g", y="flipper_length_mm")

fig, (left, right) = plt.subplots(1, 2, figsize=(12, 4), layout="constrained")
sns.scatterplot(**axes, hue="sex", ax=left)
sns.kdeplot(**axes, ax=right)
plt.show()
```

</details>

<a name="torch"></a>

## 🔥 动手学深度学习

跟着《动手学深度学习》写的 PyTorch 笔记。线性回归和 Softmax 回归都保留了手写实现，方便和框架里的写法对照。分类练习用到了 Fashion-MNIST。

- **[张量操作速查](./深度学习/pytorch学习.ipynb)**　创建张量、改变形状、索引与广播
- **[线性模型与分类](./深度学习/李沐深度学习1.ipynb)**　自动求导、梯度下降、Softmax 与交叉熵
- **[网络训练与模型构造](./深度学习/李沐深度学习2.ipynb)**　Dropout、Xavier 初始化、参数管理与自定义层

<details>
<summary><kbd>代码摘录</kbd>　用几行代码实现 Sequential 的前向传播</summary>

```python
def forward(self, inputs):
    for module in self._modules.values():
        inputs = module(inputs)
    return inputs
```

每次循环都把上一层的输出交给下一层。这里的执行顺序，取决于构造函数里注册各层的顺序。

[查看完整的 MySequential 类 →](./深度学习/mytools/fun.py)

</details>

<a name="tools"></a>

## 🧰 工具与速查

**开发**　[Git 分支与合并](./git学习/git学习.ipynb) · [Linux](./杂项/Linux学习.md)

**写作**　[Markdown](./杂项/markdown学习.md) · [LaTeX 源码](./latex_learning/latex_learning.tex) · [PDF 预览](./latex_learning/latex_learning.pdf) · [希腊字母表](./杂项/希腊字母表.md)

<a name="run"></a>

## 💻 本地运行

安装 Git LFS 后，在已配置 JupyterLab 的 Python 环境中执行以下命令。

```bash
git lfs install
git clone https://github.com/lost999tt/test.py.git
cd test.py
python -m jupyter lab
```

> [!TIP]
> 仓库里的 `.csv` 和 `.pkl` 文件由 Git LFS 管理。如果下载后只看到几行指针文本，在仓库根目录运行 `git lfs pull`。部分笔记用 `./data` 读取文件，运行时请将工作目录设为笔记所在的文件夹。

<div align="right">

[![返回顶部][top-badge]](#readme-top)

</div>

[repo]: https://github.com/lost999tt/test.py
[stars]: https://github.com/lost999tt/test.py/stargazers
[forks]: https://github.com/lost999tt/test.py/forks
[issues]: https://github.com/lost999tt/test.py/issues
[commits]: https://github.com/lost999tt/test.py/commits/master/
[seaborn]: ./数据分析及可视化/seaborn学习.ipynb
[stars-badge]: https://img.shields.io/github/stars/lost999tt/test.py?style=flat-square&logo=github&label=Stars&color=e9ab36
[forks-badge]: https://img.shields.io/github/forks/lost999tt/test.py?style=flat-square&logo=github&label=Forks&color=5187ce
[issues-badge]: https://img.shields.io/github/issues/lost999tt/test.py?style=flat-square&logo=github&label=Issues&color=799960
[commit-badge]: https://img.shields.io/github/last-commit/lost999tt/test.py?style=flat-square&logo=github&label=Updated&color=866ac2
[python-badge]: https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white
[jupyter-badge]: https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white
[torch-badge]: https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white
[cv-badge]: https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white
[top-badge]: https://img.shields.io/badge/%E2%86%91_BACK_TO_TOP-25292E?style=flat-square
