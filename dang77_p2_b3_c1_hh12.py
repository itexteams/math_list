import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang77_p2_b3_c1_hh12(self):
    # Random các hệ số nguyên dương p, q, r để AB = 3p, AC = 3q, AA' = 3r => trọng tâm G(p; q; r) nguyên
    p = randint(1, 3)
    q = randint(1, 3)
    r = randint(1, 3)
    ab_len = 3 * p
    ac_len = 3 * q
    aa_len = 3 * r

    # Tính chính xác cos(alpha) bằng SymPy
    ag_norm_sq = p**2 + q**2 + r**2
    abp_norm_sq = ab_len**2 + aa_len**2
    dot_val = p * ab_len + r * aa_len
    cos_true = sp.Rational(dot_val, 1) / (sp.sqrt(ag_norm_sq) * sp.sqrt(abp_norm_sq))
    cos_true_simp = sp.simplify(cos_true)

    if q != p:
        cos_wrong = sp.simplify(sp.sqrt(sp.Rational(q**2 + r**2, ag_norm_sq)))
    else:
        cos_wrong = sp.simplify(cos_true_simp * sp.Rational(1, 2))

    # Hình vẽ TikZ cố định tọa độ chuẩn như ảnh mẫu
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (-1.6,-1.3);\n'
        '\\coordinate (C) at (3.0,0);\n'
        '\\coordinate (Ap) at (0,2.5);\n'
        '\\coordinate (Bp) at (-1.6,1.2);\n'
        '\\coordinate (Cp) at (3.0,2.5);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) node[midway, above left] {$%s$};\n'
        '\\draw[line width=1pt, dashed] (A)--(C) node[midway, above] {$%s$};\n'
        '\\draw[line width=1pt, dashed] (A)--(Ap) node[midway, right] {$%s$};\n'
        '\\draw[line width=1pt] (B)--(C)--(Cp)--(Bp)--(B);\n'
        '\\draw[line width=1pt] (Ap)--(Bp);\n'
        '\\draw[line width=1pt] (Ap)--(Cp);\n'
        '\\draw[line width=1pt, ->] (B)--(-2.3,-1.87) node[above left] {$x$};\n'
        '\\draw[line width=1pt, ->] (C)--(3.8,0) node[above] {$y$};\n'
        '\\draw[line width=1pt, ->] (Ap)--(0,3.3) node[left] {$z$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (Ap) circle (1pt) node[above right] {$A\'$};\n'
        '\\fill (Bp) circle (1pt) node[left] {$B\'$};\n'
        '\\fill (Cp) circle (1pt) node[above right] {$C\'$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(ab_len), str(ac_len), str(aa_len))
    )

    noidungcauhoi = (
        'Cho hình lăng trụ đứng $ABC.A\'B\'C\'$ có đáy $ABC$ là tam giác vuông tại $A$. Biết $AB=%s$, $AC=%s$ và $AA\'=%s$. Xét hệ tọa độ $Oxyz$ với gốc tọa độ $O$ trùng với điểm $A$ và các tia $Ox, Oy, Oz$ lần lượt trùng với các tia $AB, AC, AA\'$ (tham khảo hình vẽ). Gọi $G$ là trọng tâm của tam giác $A\'BC$.\n'
        '%s'
        % (str(ab_len), str(ac_len), str(aa_len), hinh_ve)
    )

    # Ý a: Tọa độ điểm B
    a_da_d = '\\True Tọa độ của điểm $B$ là $(%s;0;0)$' % str(ab_len)
    a_da_s = 'Tọa độ của điểm $B$ là $(0;%s;0)$' % str(ab_len)
    list_a = [a_da_d, a_da_s]
    lg_a_d = (
        'Vì điểm $B$ nằm trên tia $Ox$ và $AB=%s$ nên tọa độ của điểm $B$ là $(%s;0;0)$. Mệnh đề đúng.'
        % (str(ab_len), str(ab_len))
    )
    lg_a_s = (
        'Vì điểm $B$ nằm trên tia $Ox$ và $AB=%s$ nên tọa độ đúng của điểm $B$ là $(%s;0;0)$, không phải $(0;%s;0)$. Mệnh đề sai.'
        % (str(ab_len), str(ab_len), str(ab_len))
    )
    list_lg_a = [lg_a_d, lg_a_s]

    # Ý b: Tọa độ trọng tâm G
    b_da_d = '\\True Tọa độ của điểm $G$ là $(%s;%s;%s)$' % (str(p), str(q), str(r))
    b_da_s = 'Tọa độ của điểm $G$ là $(%s;%s;%s)$' % (str(ab_len), str(ac_len), str(aa_len))
    list_b = [b_da_d, b_da_s]
    lg_b_d = (
        'Ta có $A\'(0;0;%s)$, $B(%s;0;0)$, $C(0;%s;0)$.\\\\\n'
        'Vì $G$ là trọng tâm tam giác $A\'BC$ nên tọa độ điểm $G$ là $\\left(\\dfrac{0+%s+0}{3};\\dfrac{0+0+%s}{3};\\dfrac{%s+0+0}{3}\\right) = (%s;%s;%s)$. Mệnh đề đúng.'
        % (str(aa_len), str(ab_len), str(ac_len), str(ab_len), str(ac_len), str(aa_len), str(p), str(q), str(r))
    )
    lg_b_s = (
        'Ta có $A\'(0;0;%s)$, $B(%s;0;0)$, $C(0;%s;0)$.\\\\\n'
        'Vì $G$ là trọng tâm tam giác $A\'BC$ nên tọa độ điểm $G$ là $\\left(\\dfrac{0+%s+0}{3};\\dfrac{0+0+%s}{3};\\dfrac{%s+0+0}{3}\\right) = (%s;%s;%s)$, không phải $(%s;%s;%s)$. Mệnh đề sai.'
        % (str(aa_len), str(ab_len), str(ac_len), str(ab_len), str(ac_len), str(aa_len), str(p), str(q), str(r), str(ab_len), str(ac_len), str(aa_len))
    )
    list_lg_b = [lg_b_d, lg_b_s]

    # Ý c: Tọa độ vectơ AB'
    c_da_d = '\\True $\\overrightarrow{AB\'}=(%s;0;%s)$' % (str(ab_len), str(aa_len))
    c_da_s = '$\\overrightarrow{AB\'}=(%s;%s;%s)$' % (str(ab_len), str(ac_len), str(aa_len))
    list_c = [c_da_d, c_da_s]
    lg_c_d = (
        'Vì $ABB\'A\'$ là hình chữ nhật nằm trong mặt phẳng $(Oxz)$ nên điểm $B\'$ có tọa độ là $(%s;0;%s)$, hơn nữa $A(0;0;0)$ nên $\\overrightarrow{AB\'}=(%s;0;%s)$. Mệnh đề đúng.'
        % (str(ab_len), str(aa_len), str(ab_len), str(aa_len))
    )
    lg_c_s = (
        'Vì $B\'$ nằm trong mặt phẳng $(Oxz)$ với $AB=%s$ và $AA\'=%s$ nên $B\'(%s;0;%s)$, suy ra $\\overrightarrow{AB\'}=(%s;0;%s)$, không phải $(%s;%s;%s)$. Mệnh đề sai.'
        % (str(ab_len), str(aa_len), str(ab_len), str(aa_len), str(ab_len), str(aa_len), str(ab_len), str(ac_len), str(aa_len))
    )
    list_lg_c = [lg_c_d, lg_c_s]

    # Ý d: Góc giữa AG và AB'
    cos_true_tex = latex(cos_true_simp)
    cos_wrong_tex = latex(cos_wrong)
    d_da_d = '\\True Gọi $\\alpha$ là số đo của góc giữa hai vectơ $\\overrightarrow{AG}$ và $\\overrightarrow{AB\'}$. Khi đó $\\cos\\alpha=%s$' % cos_true_tex
    d_da_s = 'Gọi $\\alpha$ là số đo của góc giữa hai vectơ $\\overrightarrow{AG}$ và $\\overrightarrow{AB\'}$. Khi đó $\\cos\\alpha=%s$' % cos_wrong_tex
    list_d = [d_da_d, d_da_s]
    lg_d_base = (
        'Ta có $\\overrightarrow{AG}=(%s;%s;%s)$ và $\\overrightarrow{AB\'}=(%s;0;%s)$.\\\\\n'
        'Khi đó $\\cos\\alpha = \\dfrac{\\overrightarrow{AG}\\cdot\\overrightarrow{AB\'}}{|\\overrightarrow{AG}|\\cdot|\\overrightarrow{AB\'}|} = \\dfrac{%s \\cdot %s + %s \\cdot 0 + %s \\cdot %s}{\\sqrt{%s^2+%s^2+%s^2}\\cdot\\sqrt{%s^2+0^2+%s^2}} = \\dfrac{%s}{\\sqrt{%s}\\cdot\\sqrt{%s}} = %s$.'
        % (
            str(p), str(q), str(r), str(ab_len), str(aa_len),
            str(p), str(ab_len), str(q), str(r), str(aa_len),
            str(p), str(q), str(r), str(ab_len), str(aa_len),
            str(dot_val), str(ag_norm_sq), str(abp_norm_sq), cos_true_tex,
        )
    )
    lg_d_d = lg_d_base + ' Mệnh đề đúng.'
    lg_d_s = lg_d_base + (' Vì vậy $\\cos\\alpha = %s$, không phải $%s$. Mệnh đề sai.' % (cos_true_tex, cos_wrong_tex))
    list_lg_d = [lg_d_d, lg_d_s]

    # Chọn tổ hợp sao cho có từ 1 đến 3 mệnh đề đúng
    while True:
        ia = random.choice([0, 1])
        ib = random.choice([0, 1])
        ic = random.choice([0, 1])
        id_ = random.choice([0, 1])
        answers = [list_a[ia], list_b[ib], list_c[ic], list_d[id_]]
        true_count = sum('\\True' in ans for ans in answers)
        if 1 <= true_count <= 3:
            break

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(list_a[ia]) + '}\n'
        '{' + str(list_b[ib]) + '}\n'
        '{' + str(list_c[ic]) + '}\n'
        '{' + str(list_d[id_]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(list_lg_a[ia]) + '\n'
        '\\item ' + str(list_lg_b[ib]) + '\n'
        '\\item ' + str(list_lg_c[ic]) + '\n'
        '\\item ' + str(list_lg_d[id_]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content
