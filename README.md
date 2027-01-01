# 素数轨道的模二链接与二次互反律

[阅读中文 PDF](orbit-linking.pdf) · [LaTeX 源码](orbit-linking.tex) · [精确复算程序](verify.py)

给定不同的奇素数 $p,q$，沿 $q$ 的轨道绕一圈，与 $p$ 相关的两个方向会不会互换？这份笔记从归一化的时间平移群构造配对，讨论局部读数何时来自算术张量曲线（ATC）上的同一个二重覆盖。

## 数学结论

令 $D_p=\{i/p:1\leq i\leq (p-1)/2\}$。我们把 $p$ 等分平移的置换定向与半圆上的交点计数联系起来。交点公式为

$$
\ell(p,q)=\#\{(x,y)\in D_p\times D_q:y<x\}\pmod 2.
$$

倍二覆盖上的两种取半解释了这个公式。两个方向的计数将矩形分成互补的两部分，区间端值给出互反符号。将置换符号与有限域中的平方性比较，即得

$$
(-1)^{\ell(p,q)}=\left(\frac qp\right),\qquad
\ell(p,q)+\ell(q,p)=\frac{p-1}{2}\frac{q-1}{2}\pmod2.
$$

例如 $D_7=\{1/7,2/7,3/7\}$，$D_3=\{1/3\}$。只有 $3/7$ 在 $1/3$ 右边，另有两个点在其左边。因此 $\ell(7,3)=1$，$\ell(3,7)=0$。

## 内禀性和依赖范围

| 页码 | 结果 | 输入 |
| --- | --- | --- |
| 1–4 | 有序配对、交点公式、二次互反律 | 带固定时间尺度的周期轨道、圆的整数倍映射、初等有限域运算 |
| 5 | 等变二值特征的延拓判据 | 紧运动群和稠密生成的返回元 |
| 6 | 有标记的 ATC 上存在唯一这样的连续特征，无穷处反射给出边界奇偶性 | 预印本的有限标记与剩余作用 |
| 7 | 弱化输入后的反例、文献和源码锚点 | 平凡紧群模型与原始资料 |

前四页不调用高斯和、数域分歧分类、类域论或既有互反律。半圆计数与 Eisenstein 格点证明有相同的组合核心，置换符号对应 Zolotarev 引理。第六页的比较使用了已标记的有限根集。删掉这些算术标记后，如何仅由 ATC 的截面或对偶性证明同一个全局延拓，仍有待研究。这里没有主张得到 ATC 空间内的三维纽结不变量。

## 复算与编译

程序仅需 Python 3.9 或更高版本的标准库，使用有理数和整数运算。

```sh
python verify.py --pair 7 3
python verify.py --limit 199
```

第二个命令检查 45 个奇素数的 1,980 个有序异素数对。复算限于有限公式，无法替代全局延拓的数学证明。

PDF 使用 TeX Live、XeLaTeX、CTeX、Fandol 字体和 TikZ 编译。在仓库根目录运行

```sh
latexmk -xelatex -interaction=nonstopmode -halt-on-error orbit-linking.tex
```

## 资料与版本

- [OpenAI Math 第 389 系列导读](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.pdf)
- [第一篇的返回元与位置标记](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.tex#L26343)
- [Eisenstein 的格点证明](https://dms.umontreal.ca/~revealed/Appendix8A.pdf) 与 [Zolotarev 的置换方法](https://public.websites.umich.edu/~hlm/nzm/quadrec.pdf)
- [Morishita, Linking Numbers and Legendre Symbols](https://doi.org/10.1007/978-1-4471-2158-9_4)

本仓库是一份使用 AI 辅助撰写的独立研究笔记，未经同行评审。上游理论的结构陈述按假设使用。文中不主张新证明的优先权，也不代表 OpenAI 发表结论。
