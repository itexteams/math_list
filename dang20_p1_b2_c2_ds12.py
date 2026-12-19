
import random
import math
from sympy import *

def bt_dang20_p1_b2_c2_ds12(self):
    def chuan_hoa_dau(chuoi):
        return chuoi.replace('- -', '+').replace('+ -', '-')
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        du = ['$s^2 = \\dfrac{1}{n}\\left[m_1(x_1 - \\overline{x})^2 + \\dots + m_k(x_k - \\overline{x})^2\\right]$']
        da = chuan_hoa_dau(random.choice(du))
        s = [
            '$s^2 = \\dfrac{1}{n}\\left[m_1(x_1 - \\overline{x}) + \\dots + m_k(x_k - \\overline{x})\\right]$',
            '$s^2 = \\dfrac{1}{n}\\left(m_1x_1^2 + \\dots + m_kx_k^2\\right) - \\overline{x}$',
            '$s^2 = \\dfrac{1}{n}\\left(m_1x_1^2 + \\dots + m_kx_k^2\\right) + \\overline{x}^2$'
        ]
        das1 = chuan_hoa_dau(random.choice(s))
        s.remove(das1)
        das2 = chuan_hoa_dau(random.choice(s))
        s.remove(das2)
        das3 = chuan_hoa_dau(random.choice(s))
        noidungcauhoi = chuan_hoa_dau('Cho mẫu số liệu ghép nhóm gồm $k$ nhóm, nhóm thứ $i$ có giá trị đại diện $x_i$ và tần số $m_i$ ($i = 1, 2, \\dots, k$); cỡ mẫu $n = m_1 + \\dots + m_k$ và số trung bình là $\\overline{x}$. Phương sai của mẫu số liệu được tính theo công thức nào dưới đây? ')
        da_d = ('\\True ' + str(da))
        da_s1 = str(das1)
        da_s2 = str(das2)
        da_s3 = str(das3)
        list_1 = [da_d, da_s1, da_s2, da_s3]
        random.shuffle(list_1)
        loigiai = chuan_hoa_dau('Theo định nghĩa, phương sai của mẫu số liệu ghép nhóm được tính theo công thức $s^2 = \\dfrac{1}{n}\\left[m_1(x_1 - \\overline{x})^2 + \\dots + m_k(x_k - \\overline{x})^2\\right]$.')
    content = ('\\begin{minipage}{\\textwidth}\n'
    '\\begin{ex}\n'+ str(noidungcauhoi)+
    '\\choice \n'
    '{'+str(list_1[1])+'}\n'
    '{'+str(list_1[2])+'}\n'
    '{'+str(list_1[3])+'}\n'
    '{'+str(list_1[0])+'}\n'
    '\\loigiai{'+str(loigiai)+'}\n'
    '\\end{ex}\n\\end{minipage}\n\n')
    return content