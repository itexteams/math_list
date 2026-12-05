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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP


def bt_dang16_p3_b2_c2_ds12(self):
    def format_vn(val, dec=None):
        if dec is not None:
            d = Decimal(str(val)).quantize(Decimal(dec), rounding=ROUND_HALF_UP)
            s = str(d)
        else:
            if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
                s = str(int(val))
            else:
                s = str(round(val, 4))
                if '.' in s:
                    s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')
    
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        while True:
            start_val = random.choice([70, 75, 80, 85, 90])
            step = random.choice([12, 14, 15, 16, 18, 20])
            
            raw_data = []
            for i in range(5):
                low = start_val + i * step
                high = low + step
                count = randint(2, 6)
                for _ in range(count):
                    if random.random() < 0.65:
                        val = round(random.uniform(low + 0.5, high - 0.5), 1)
                    else:
                        val = randint(low + 1, high - 1)
                    raw_data.append(val)
            
            n = len(raw_data)
            if not (16 <= n <= 24):
                continue
                
            random.shuffle(raw_data)
            
            # Tính toán mẫu số liệu gốc
            mean_raw = sum(raw_data) / n
            var_raw = sum((x_i - mean_raw)**2 for x_i in raw_data) / n
            s_raw = math.sqrt(var_raw)
            
            if s_raw == 0:
                continue
                
            # Lập bảng tần số ghép nhóm
            groups = []
            midpoints = []
            freqs = []
            for i in range(5):
                low = start_val + i * step
                high = low + step
                groups.append((low, high))
                midpoints.append((low + high) / 2.0)
                freq = sum(1 for v in raw_data if low <= v < high)
                freqs.append(freq)
                
            # Tính toán mẫu số liệu ghép nhóm
            mean_grp = sum(freqs[i] * midpoints[i] for i in range(5)) / n
            var_grp = sum(freqs[i] * (midpoints[i] - mean_grp)**2 for i in range(5)) / n
            s_grp = math.sqrt(var_grp)
            
            # Sai số tương đối (%)
            rel_err = abs(s_grp - s_raw) / s_raw * 100
            
            # Làm tròn đến hàng phần trăm
            kq_dec = Decimal(str(rel_err)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            
            # Kiểm tra điều kiện kết quả: 4 ký tự (VD: 1,23 hoặc 9,99)
            if Decimal('1.00') <= kq_dec <= Decimal('9.99'):
                kq_str = str(kq_dec).replace('.', ',')
                break
    
        # Tạo chuỗi bảng số liệu gốc
        half = (n + 1) // 2
        row1_str = " & ".join(["$" + format_vn(v) + "$" for v in raw_data[:half]])
        row2_items = ["$" + format_vn(v) + "$" for v in raw_data[half:]]
        while len(row2_items) < half:
            row2_items.append("")
        row2_str = " & ".join(row2_items)
        col_spec = "c" * half
        
        bang_goc = (
            "\\begin{center}\n"
            "\\begin{tabular}{" + col_spec + "}\n"
            + row1_str + " \\\\\n"
            + row2_str + "\n"
            "\\end{tabular}\n"
            "\\end{center}\n"
        )
    
        # Tạo bảng tần số ghép nhóm trong lời giải
        group_headers = " & ".join(["$[" + format_vn(g[0]) + "; " + format_vn(g[1]) + ")$" for g in groups])
        midpoint_cells = " & ".join(["$" + format_vn(m) + "$" for m in midpoints])
        freq_cells = " & ".join(["$" + str(f) + "$" for f in freqs])
        
        bang_ghep_nhom = (
            "\\begin{center}\n"
            "\\begin{tabular}{|l|c|c|c|c|c|}\n"
            "\\hline\n"
            "Nhóm & " + group_headers + " \\\\\n"
            "\\hline\n"
            "Giá trị đại diện & " + midpoint_cells + " \\\\\n"
            "\\hline\n"
            "Tần số & " + freq_cells + " \\\\\n"
            "\\hline\n"
            "\\end{tabular}\n"
            "\\end{center}\n"
        )
    
        year_start = randint(2000, 2005)
        year_end = year_start + n - 1
        end_first_group = start_val + step
    
        s_raw_str = format_vn(s_raw, '0.0001')
        s_grp_str = format_vn(s_grp, '0.0001')
        mean_raw_str = format_vn(mean_raw, '0.0001')
        mean_grp_str = format_vn(mean_grp, '0.0001')
    
        # Nội dung câu hỏi
        noidungcauhoi = ('''Thống kê tổng số giờ nắng trong tháng $9$ tại một trạm quan trắc trong các năm từ $%s$ đến $%s$ được thống kê như sau:
    %sAnh $A$ lập một bảng tần số ghép nhóm với nhóm đầu tiên là $[%s; %s)$ và độ dài mỗi nhóm bằng $%s$ từ mẫu số liệu trên. Hãy tính sai số tương đối của độ lệch chuẩn của mẫu số liệu ghép nhóm so với độ lệch chuẩn của mẫu số liệu gốc. (Đơn vị $\\%%$, làm tròn kết quả đến hàng phần trăm).'''
                         %(str(year_start), str(year_end),
                           bang_goc,
                           format_vn(start_val), format_vn(end_first_group), format_vn(step)
                         ))
    
        # Nội dung lời giải
        loigiai = ('''Cỡ mẫu của mẫu số liệu gốc là $n = %s$. \\\\
                   Số trung bình của mẫu số liệu gốc là $\\overline{x} \\approx %s$. \\\\
                   Phương sai và độ lệch chuẩn của mẫu số liệu gốc là: \\\\
                   $s^2 = \\dfrac{1}{%s} \\sum_{i=1}^{%s} (x_i - \\overline{x})^2 \\Rightarrow s \\approx %s$. \\\\
                   Chia mẫu số liệu thành $5$ nhóm với độ dài mỗi nhóm bằng $%s$ bắt đầu từ $[%s; %s)$, ta có bảng tần số ghép nhóm cùng giá trị đại diện của từng nhóm như sau:
    %s               Số trung bình của mẫu số liệu ghép nhóm là: \\\\
                   $\\overline{x}_g = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} \\approx %s$. \\\\
                   Độ lệch chuẩn của mẫu số liệu ghép nhóm là: \\\\
                   $s_g = \\sqrt{\\dfrac{1}{%s}\\left[%s(%s - \\overline{x}_g)^2 + %s(%s - \\overline{x}_g)^2 + %s(%s - \\overline{x}_g)^2 + %s(%s - \\overline{x}_g)^2 + %s(%s - \\overline{x}_g)^2\\right]} \\approx %s$. \\\\
                   Sai số tương đối của độ lệch chuẩn của mẫu số liệu ghép nhóm so với độ lệch chuẩn của mẫu số liệu gốc là: \\\\
                   $\\delta = \\dfrac{|s_g - s|}{s} \\cdot 100\\%% = \\dfrac{|%s - %s|}{%s} \\cdot 100\\%% \\approx %s\\%%$.'''
                   %(str(n),
                     mean_raw_str,
                     str(n), str(n), s_raw_str,
                     format_vn(step), format_vn(start_val), format_vn(end_first_group),
                     bang_ghep_nhom,
                     str(freqs[0]), format_vn(midpoints[0]),
                     str(freqs[1]), format_vn(midpoints[1]),
                     str(freqs[2]), format_vn(midpoints[2]),
                     str(freqs[3]), format_vn(midpoints[3]),
                     str(freqs[4]), format_vn(midpoints[4]),
                     str(n), mean_grp_str,
                     str(n),
                     str(freqs[0]), format_vn(midpoints[0]),
                     str(freqs[1]), format_vn(midpoints[1]),
                     str(freqs[2]), format_vn(midpoints[2]),
                     str(freqs[3]), format_vn(midpoints[3]),
                     str(freqs[4]), format_vn(midpoints[4]),
                     s_grp_str,
                     s_grp_str, s_raw_str, s_raw_str, kq_str
                   ))
    
        # Đáp án
        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) + '\\loigiai{ \n' + str(loigiai) + '}\n' '\\end{ex}\n \\end{minipage} \n\n')

    return content

