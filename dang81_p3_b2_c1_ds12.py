import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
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
from decimal import Decimal, ROUND_HALF_UP
def bt_dang81_p3_b2_c1_ds12(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        t = symbols('t')
        
        # Chọn ngẫu nhiên các tham số sao cho đồ thị đẹp và tốc độ lớn nhất là số đẹp (nguyên)
        while True:
            T = random.choice([8, 10, 12, 16, 18, 20])
            c = random.choice([Rational(1, 2), Rational(1, 1), Rational(3, 2)])
            delta_h = random.choice([Rational(1, 1), Rational(3, 2), Rational(2, 1), Rational(5, 2), Rational(3, 1)])
            
            # Tốc độ dâng lớn nhất (cm/giờ) = 100 * (3 * delta_h) / (2 * T) = 150 * delta_h / T
            max_speed_cm = Rational(150) * delta_h / T
            if max_speed_cm.is_integer and 1 <= int(max_speed_cm) <= 999:
                break
    
        h_max = c + delta_h
        a = 6 * delta_h / (T**3)
        
        # Hàm số độ cao h(t) = -a/3 * t^3 + a*T/2 * t^2 + c
        coef_t3 = -a / 3
        coef_t2 = a * T / 2
        h_t = coef_t3 * t**3 + coef_t2 * t**2 + c
        
        # Đạo hàm h'(t) và h''(t)
        dh1 = sp.diff(h_t, t)
        dh2 = sp.diff(dh1, t)
        
        t0 = Rational(T, 2)
        max_speed_m = dh1.subs(t, t0)
        
        # Làm tròn kết quả bằng Decimal (theo yêu cầu)
        number = Decimal(str(float(max_speed_cm)))
        kq = number.quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')
        
        # Chuẩn bị số liệu vẽ hình TikZ
        x_scale = 5.0 / T
        y_scale = 2.5 / float(h_max)
        
        # Tọa độ trục t và các vạch chia
        t_step = 2 if T <= 12 else 4
        t_ticks = []
        for val in range(t_step, T + 1, t_step):
            px = round(val * x_scale, 3)
            t_ticks.append("\\draw[line width=1pt] (%s,0.06)--(%s,-0.06) node[below] {$%d$};" % (px, px, val))
        t_ticks_str = "\n        ".join(t_ticks)
        
        # Tọa độ trục h và các vạch chia
        h_step = 0.5
        h_ticks = []
        cur = 0.5
        while cur <= float(h_max) + 1e-6:
            py = round(cur * y_scale, 3)
            label_val = str(int(cur)) if abs(cur - round(cur)) < 1e-6 else str(round(cur, 1)).replace('.', ',')
            h_ticks.append("\\draw[line width=1pt] (0.06,%s)--(-0.06,%s) node[left] {$%s$};" % (py, py, label_val))
            cur += h_step
        h_ticks_str = "\n        ".join(h_ticks)
        
        # Định dạng biểu thức hàm số để vẽ trong TikZ
        a_float = float(coef_t3)
        b_float = float(coef_t2)
        c_float = float(c)
        
        tikz_code = (
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "        \\draw[->, line width=1pt] (0,0) -- (5.8,0) node[right] {$t$ (giờ)};\n"
            "        \\draw[->, line width=1pt] (0,0) -- (0,3.2) node[above] {$h$ (m)};\n"
            "        \\node[below left] at (0,0) {$0$};\n"
            "        %s\n"
            "        %s\n"
            "        \\draw[line width=1pt, dashed] (0,%.3f) -- (%.3f,%.3f) -- (%.3f,0);\n"
            "        \\draw[line width=1pt, smooth, domain=0:%d, samples=100] plot (\\x*%.4f, {(%.8f*\\x*\\x*\\x + %.8f*\\x*\\x + %.4f)*%.4f});\n"
            "        \\fill (0,%.3f) circle (1pt);\n"
            "        \\fill (%.3f,%.3f) circle (1pt);\n"
            "\\end{tikzpicture}\n"
        ) % (
            t_ticks_str,
            h_ticks_str,
            float(h_max) * y_scale, T * x_scale, float(h_max) * y_scale, T * x_scale,
            T, x_scale, a_float, b_float, c_float, y_scale,
            float(c) * y_scale,
            T * x_scale, float(h_max) * y_scale
        )
    
        # Định dạng số thập phân có dấu phẩy cho lời giải nếu có
        max_speed_m_str = latex(max_speed_m)
        
        # Nội dung câu hỏi
        noidungcauhoi = (
            """\\immini{Tại một cảng biển, trong khoảng thời gian từ $0$ giờ đến $%d$ giờ của một ngày, độ cao mực nước (tính bằng mét) so với mực nước chuẩn được mô hình hóa bởi hàm số \\\\
            $h(t)=%s, \\quad 0 \\le t \\le %d,$ \\\\
            trong đó $t$ là thời gian tính bằng giờ (đồ thị như hình bên). Đạo hàm $h'(t)$ biểu thị tốc độ dâng của mực nước tại thời điểm $t$ (tính bằng m/giờ). Trong khoảng thời gian trên, tốc độ dâng lớn nhất của mực nước là bao nhiêu cm/giờ?} {%s} """ 
        ) % (T, latex(h_t), T, tikz_code)
    
        # Nội dung lời giải
        loigiai = (
            "Ta có hàm số biểu thị độ cao mực nước là $h(t)=%s$ với $0 \\le t \\le %d$. \\\\\n"
            "Tốc độ dâng của mực nước tại thời điểm $t$ là:\n"
            "$$v(t) = h'(t) = %s.$$ \\\\\n"
            "Xét hàm số $v(t) = %s$ trên đoạn $[0; %d]$. \\\\\n"
            "Ta có đạo hàm $v'(t) = %s$. \\\\\n"
            "Giải phương trình $v'(t) = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow t = %s$ (thỏa mãn $0 \\le t \\le %d$). \\\\\n"
            "Tính giá trị của $v(t)$ tại các điểm $t = 0$, $t = %s$ và $t = %d$: \\\\\n"
            "$v(0) = 0$, \\\\\n"
            "$v(%s) = %s$, \\\\\n"
            "$v(%d) = 0$. \\\\\n"
            "Vậy tốc độ dâng lớn nhất của mực nước là $%s$ (m/giờ). \\\\\n"
            "Đổi đơn vị: $%s\\text{ m/giờ} = %s \\cdot 100\\text{ cm/giờ} = %s\\text{ cm/giờ}$."
        ) % (
            latex(h_t), T,
            latex(dh1),
            latex(dh1), T,
            latex(dh2),
            latex(dh2), latex(t0), T,
            latex(t0), T,
            latex(t0), max_speed_m_str,
            T,
            max_speed_m_str,
            max_speed_m_str, max_speed_m_str, kq_str
        )
    
        # Đáp án
        dapan = "\\shortans[0]{$%s$}\n" % (str(kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = (
        "\\begin{minipage}{\\textwidth} \n"
        "\\begin{ex}\n" + str(noidungcauhoi) + str(dapan) + "\\loigiai{ \n" + str(loigiai) + "}\n"
        "\\end{ex}\n \\end{minipage} \n\n" )

    return content
