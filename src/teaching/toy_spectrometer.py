"""教学脚本：仅 numpy + matplotlib；不需要实测 A。

用途：验证 C0/E3 的公式与指标代码，不产生论文结果。
运行：python src/teaching/toy_spectrometer.py
输出：src/teaching/processed/toy/
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'src' / 'teaching' / 'processed' / 'toy'
OUT.mkdir(parents=True, exist_ok=True)
np.set_printoptions(precision=4, suppress=True)

# 1) 一个欠定光谱仪：两条不同光谱产生相同响应
A_small = np.array([[1., 1., 0.], [0., 1., 1.]])
x1 = np.array([1., 2., 1.]); x2 = np.array([2., 1., 2.])
print('=== same response ===')
print('A*x1 =', A_small @ x1, ' A*x2 =', A_small @ x2)
print('rank(A)=', np.linalg.matrix_rank(A_small))

# 2) 从中心化、协方差到SVD/PCA的手算例子
X = np.array([[2., 4.], [3., 6.], [4., 8.]])
mu = X.mean(axis=0); Xc = X - mu
C = Xc.T @ Xc / (len(X)-1)
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
print('\n=== PCA by SVD ===')
print('mean:', mu, '\ncentered:\n', Xc, '\ncovariance:\n', C)
print('singular values:', s, '\nprincipal component 1:', Vt[0])
print('covariance eigenvalues:', s*s/(len(X)-1))
print('reconstruct with k=1:\n', (Xc @ Vt[:1].T) @ Vt[:1] + mu)

# 3) 假想3点谱，2通道 + 光谱先验；改变先验会改变AB的可恢复性
B_bad = np.array([[1.,0.],[0.,1.],[1.,0.]])
B_good = np.array([[1.,0.],[0.,1.],[1.,1.]])
for name, B in [('bad', B_bad), ('good', B_good)]:
    M = A_small @ B
    sing = np.linalg.svd(M, compute_uv=False)
    print(f'\n{name} prior: AB=\n{M}\nsingular values={sing}, rank={np.linalg.matrix_rank(M)}')

# 4) 示意一个病态矩阵中小奇异值如何放大噪声；Ridge如何抑制
rng = np.random.default_rng(20261027)
M = np.diag([1.0, .02]); true_c = np.array([1., 1.])
noise_sd = .01; trials = 2000
b = M @ true_c + rng.normal(0, noise_sd, size=(trials,2))
ls = np.linalg.lstsq(M, b.T, rcond=None)[0].T
alpha = .001
ridge = np.linalg.solve(M.T @ M + alpha*np.eye(2), M.T @ b.T).T
print('\n=== inverse noise demonstration ===')
print('LS mean error:', np.mean(np.linalg.norm(ls-true_c, axis=1)))
print('Ridge mean error:', np.mean(np.linalg.norm(ridge-true_c, axis=1)))

# 5) 图示奇异值和两方法的第二系数估计分布
fig, ax = plt.subplots()
ax.hist(ls[:,1], bins=55, alpha=.6, label='least squares')
ax.hist(ridge[:,1], bins=55, alpha=.6, label='ridge')
ax.axvline(true_c[1], linestyle='--', label='true coefficient')
ax.set(xlabel='Estimated coefficient 2', ylabel='Count', title='Small singular value amplifies noise')
ax.legend(); fig.tight_layout(); fig.savefig(OUT/'noise_and_ridge.png', dpi=160); plt.close(fig)

# 6) 白化示例：两通道的噪声标准差不同
sd = np.array([1., 10.]); covariance = np.diag(sd**2)
W = np.diag(1/sd)
print('\n=== whitening ===')
print('W Sigma W^T =\n', W @ covariance @ W.T)
print('raw residual [5,5] weighted loss =', np.linalg.norm(W @ np.array([5.,5.]))**2)
print('Plots at:', OUT)
