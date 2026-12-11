import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def bt_dang28_p3_b2_c3_ds10(self):
    def format_num(val, dec_places=2):
        if hasattr(val, 'p') and hasattr(val, 'q'):
            d = Decimal(val.p) / Decimal(val.q)
        else:
            d = Decimal(str(float(val)))
        if dec_places == 1:
            q = d.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        else:
            q = d.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        return str(q).replace('.', ',')
    
    # Khai báo biến
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    
    if dang == '1':
        dem_vong_lap = 0
        while True:
            dem_vong_lap += 1
            v1, v2, v3, v4, v5 = 35, 36, 37, 38, 39
            n1 = randint(2, 6)
            n2 = randint(3, 7)
            n4 = randint(7, 14)
            n5 = randint(6, 12)
            # Chọn tần số ẩn x_val tại cỡ giày 37 sao cho vị trí N/2 nằm đúng ranh giới giữa cỡ 37 và cỡ 38
            # Khi đó n1 + n2 + x_val == n4 + n5 == N/2 => x_{N/2} = 37 và x_{N/2 + 1} = 38 => Me = 37,5 duy nhất chốt được x!
            x_val = (n4 + n5) - (n1 + n2)
            
            if 4 <= x_val <= 12:
                N = n1 + n2 + x_val + n4 + n5
                tong_val = n1*v1 + n2*v2 + x_val*v3 + n4*v4 + n5*v5
                x_tb = Rational(tong_val, N)
                
                kq_float = float(x_tb)
                if 10 <= kq_float < 100:
                    kq_str = format_num(x_tb, 1) # Dạng xx,x (4 ký tự)
                    round_text = "hàng phần mười"
                    if (len(kq_str) == 4 and x_tb.q != 1) or dem_vong_lap > 500:
                        break
    
        c12 = n1 + n2
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Cửa hàng giày thể thao thống kê cỡ giày bán được trong một ngày qua bảng phân bố tần số sau:
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|c|}
\\hline
Cỡ giày & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
Số đôi bán được & $%s$ & $%s$ & $x$ & $%s$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Biết trung vị của mẫu số liệu trên là $M_e = 37,5$ và số đôi giày cỡ $37$ bán được là số nguyên dương $x$. Tính cỡ giày trung bình bán được trong ngày hôm đó (làm tròn kết quả đến %s).'''
                         % (v1, v2, v3, v4, v5,
                            n1, n2, n4, n5,
                            round_text))
    
        # Nội dung lời giải
        loigiai = ('''Gọi $n$ là tổng số đôi giày bán được trong ngày, ta có:
$$n = %s + %s + x + %s + %s = x + %s.$$
Sắp xếp mẫu số liệu theo thứ tự không giảm, ta thấy tổng tần số của hai cỡ giày $35$ và $36$ là $%s + %s = %s$, còn tổng tần số của hai cỡ giày $38$ và $39$ là $%s + %s = %s$. \\\\
Vì trung vị của mẫu số liệu là $M_e = 37,5 = \\dfrac{37 + 38}{2}$ nên cỡ mẫu $n$ phải là số chẵn ($n = 2k$), đồng thời số liệu thứ $k$ phải bằng $37$ và số liệu thứ $k + 1$ phải bằng $38$. \\\\
Điều này xảy ra khi và chỉ khi tổng tần số từ cỡ $35$ đến cỡ $37$ đúng bằng tổng tần số từ cỡ $38$ đến cỡ $39$:
$$%s + x = %s \\Leftrightarrow x = %s.$$
Khi đó tổng cỡ mẫu là $n = %s + %s = %s$. \\\\
Cỡ giày trung bình bán được trong ngày là:
$$\\overline{x} = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = %s \\approx %s.$$'''
                   % (n1, n2, n4, n5, c12 + n4 + n5,
                      n1, n2, c12, n4, n5, n4 + n5,
                      c12, n4 + n5, x_val,
                      x_val, c12 + n4 + n5, N,
                      n1, v1, n2, v2, x_val, v3, n4, v4, n5, v5, N, latex(x_tb), kq_str))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    elif dang == '2':
        dem_vong_lap = 0
        while True:
            dem_vong_lap += 1
            v1, v2, v3, v4, v5 = 6, 7, 8, 9, 10
            # Chọn tứ phân vị thứ nhất Q1 = 6,5 (ranh giới giữa điểm 6 và điểm 7)
            # Nửa dưới mẫu số liệu có M = 2k phần tử (với k = n1) sao cho n1 = n2 + n3 + x_val + n4 + n5
            # Khi đó tổng cỡ mẫu N = 2M = 4n1 chia hết cho 4, phần tử thứ n1 là 6, phần tử thứ n1 + 1 là 7 => Q1 = 6,5 duy nhất!
            n1 = randint(8, 15)
            n2 = randint(2, 4)
            n3 = randint(2, 4)
            n5 = randint(1, 3)
            x_val = n1 - (n2 + n3 + n5)
            
            if 2 <= x_val <= 6:
                N = 2 * n1
                tong_val = n1*v1 + n2*v2 + n3*v3 + x_val*v4 + n5*v5
                x_tb = Rational(tong_val, N)
                
                kq_float = float(x_tb)
                if 1 <= kq_float < 10:
                    kq_str = format_num(x_tb, 2) # Dạng x,xx (4 ký tự)
                    round_text = "hàng phần trăm"
                    if (len(kq_str) == 4 and x_tb.q != 1) or dem_vong_lap > 500:
                        break
        
        c235 = n2 + n3 + n5
        
        # Nội dung câu hỏi
        noidungcauhoi = ('''Thống kê điểm kiểm tra môn Toán của một lớp học được cho trong bảng phân bố tần số sau:
\\begin{center}
\\begin{tabular}{|l|c|c|c|c|c|}
\\hline
Điểm & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\
\\hline
Số học sinh & $%s$ & $%s$ & $%s$ & $x$ & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
Biết tứ phân vị thứ nhất của mẫu số liệu trên là $Q_1 = 6,5$ và số học sinh đạt điểm $9$ là số nguyên dương $x$. Tính điểm trung bình của lớp học đó (làm tròn kết quả đến %s).'''
                         % (v1, v2, v3, v4, v5,
                            n1, n2, n3, n5,
                            round_text))
        
        # Nội dung lời giải
        loigiai = ('''Gọi $n$ là tổng số học sinh của lớp, ta có:
$$n = %s + %s + %s + x + %s = x + %s.$$
Sắp xếp mẫu số liệu theo thứ tự không giảm. Vì tứ phân vị thứ nhất của mẫu số liệu là $Q_1 = 6,5 = \\dfrac{6 + 7}{2}$ nên nửa dưới của mẫu số liệu phải có số phần tử là số chẵn $2k$ ($k \\in \\mathbb{N}^*$), đồng thời phần tử thứ $k$ bằng $6$ và phần tử thứ $k + 1$ bằng $7$. \\\\
Do có $%s$ học sinh đạt điểm $6$ nên $k = %s$, suy ra nửa dưới có $2 \\cdot %s = %s$ học sinh và tổng số học sinh của cả lớp là:
$$n = 2 \\cdot %s = %s.$$
Từ đó ta tìm được:
$$x + %s = %s \\Leftrightarrow x = %s.$$
Điểm trung bình của lớp học là:
$$\\overline{x} = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = %s \\approx %s.$$'''
                   % (n1, n2, n3, n5, n1 + c235,
                      n1, n1, n1, N,
                      N, 2 * N,
                      n1 + c235, 2 * N, x_val,
                      n1, v1, n2, v2, n3, v3, x_val, v4, n5, v5, 2 * N, latex(x_tb), kq_str))
        
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)
    
    # Xuất câu hỏi
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n')
    return content