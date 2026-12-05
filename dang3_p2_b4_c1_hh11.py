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


def bt_dang3_p2_b4_c1_hh11(self):
    configs = [
        ('P', 'Q', 'A', 'B', 'C', 'D', "A'", "B'", "C'", "D'", 'O', "O'"),
        ('\\alpha', '\\beta', 'A', 'B', 'C', 'D', "A'", "B'", "C'", "D'", 'O', "O'"),
        ('\\alpha', '\\beta', 'M', 'N', 'P', 'Q', "M'", "N'", "P'", "Q'", 'O', "O'"),
        ('P', 'Q', 'E', 'F', 'G', 'H', "E'", "F'", "G'", "H'", 'I', "I'"),
        ('\\alpha', '\\beta', 'A', 'B', 'C', 'D', 'A_1', 'B_1', 'C_1', 'D_1', 'I', 'I_1')
    ]
    P_name, Q_name, A, B, C, D, Ap, Bp, Cp, Dp, O, Op = random.choice(configs)
    base_name = A + B + C + D
    top_name = Ap + Bp + Cp + Dp
    rA, rB, rC, rD = A + Ap, B + Bp, C + Cp, D + Dp
    OOp = O + Op
    noidungcauhoi = (r'''Trong mặt phẳng $(%s)$, cho hình bình hành $%s$. Vẽ các nửa đường thẳng song song nhau, nằm về một phía đối với mặt phẳng $(%s)$ và lần lượt đi qua các điểm $%s, %s, %s, %s$. Một mặt phẳng $(%s)$ cắt bốn nửa đường thẳng đó lần lượt tại $%s, %s, %s, %s$ sao cho độ dài các đoạn thẳng $%s, %s, %s, %s$ đôi một khác nhau.''' % (P_name, base_name, P_name, A, B, C, D, Q_name, Ap, Bp, Cp, Dp, rA, rB, rC, rD))
    tikz_code = (r'''\begin{center}
    \begin{tikzpicture}[line join=round, line cap=round, line width=1pt, scale=0.85]
    \coordinate (A) at (0,0);
    \coordinate (B) at (3,0);
    \coordinate (D) at (1.5,1.3);
    \coordinate (C) at (4.5,1.3);
    \coordinate (O) at (2.25,0.65);
    \coordinate (A1) at (0,2.8);
    \coordinate (B1) at (3,2.5);
    \coordinate (D1) at (1.5,4.5);
    \coordinate (C1) at (4.5,4.2);
    \coordinate (O1) at (2.25,3.5);
    \coordinate (At) at (0,5.4);
    \coordinate (Bt) at (3,5.4);
    \coordinate (Dt) at (1.5,5.4);
    \coordinate (Ct) at (4.5,5.4);
    \draw (A)--(B)--(C) (A)--(At) (B)--(Bt) (C)--(Ct) (D1)--(Dt);
    \draw (A1)--(B1)--(C1)--(D1)--cycle (A1)--(C1) (B1)--(D1);
    \draw[dashed] (A)--(D)--(C) (A)--(C) (B)--(D) (D)--(D1) (O)--(O1);
    \fill (A) circle (1.5pt) node[below left]{$%s$};
    \fill (B) circle (1.5pt) node[below right]{$%s$};
    \fill (C) circle (1.5pt) node[right]{$%s$};
    \fill (D) circle (1.5pt) node[above left]{$%s$};
    \fill (O) circle (1.5pt) node[below]{$%s$};
    \fill (A1) circle (1.5pt) node[left]{$%s$};
    \fill (B1) circle (1.5pt) node[below right]{$%s$};
    \fill (C1) circle (1.5pt) node[right]{$%s$};
    \fill (D1) circle (1.5pt) node[above left]{$%s$};
    \fill (O1) circle (1.5pt) node[above]{$%s$};
    \end{tikzpicture}
    \end{center}''' % (A, B, C, D, O, Ap, Bp, Cp, Dp, Op))
    face_mode = random.choice([0, 1])
    if face_mode == 0:
        f1 = A + Ap + Dp + D
        f2 = B + Bp + Cp + C
        ray_pair_1, ray_pair_2 = rA, rB
        base_e1, base_e2 = A + D, B + C
        top_e1, top_e2 = Ap + Dp, Bp + Cp
        f3 = A + Ap + Bp + B
        f4 = C + Cp + Dp + D
        top_e3, top_e4 = Ap + Bp, Cp + Dp
    else:
        f1 = A + Ap + Bp + B
        f2 = C + Cp + Dp + D
        ray_pair_1, ray_pair_2 = rA, rD
        base_e1, base_e2 = A + B, D + C
        top_e1, top_e2 = Ap + Bp, Cp + Dp
        f3 = A + Ap + Dp + D
        f4 = B + Bp + Cp + C
        top_e3, top_e4 = Ap + Dp, Bp + Cp
    nb_da_1_d = r'\True Mặt phẳng $(%s)$ song song với mặt phẳng $(%s)$' % (f1, f2)
    nb_da_1_s = r'Mặt phẳng $(%s)$ song song với mặt phẳng $(%s)$' % (base_name, top_name)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    nb_da_1 = random.choice(list_nb_da_1)
    list_nb_1 = [nb_da_1]
    loigiai_nb_1 = (r'''Ta có $%s \parallel %s$ và $%s \parallel %s$ nên $(%s) \parallel (%s)$. Mặt khác, nếu $(%s) \parallel (%s)$ thì tứ giác $%s$ là hình bình hành, suy ra $%s = %s$ (mâu thuẫn giả thiết các đoạn thẳng có độ dài đôi một khác nhau), nên $(%s)$ không song song với $(%s)$.''' % (ray_pair_1, ray_pair_2, base_e1, base_e2, f1, f2, base_name, top_name, A + Ap + Bp + B, rA, rB, base_name, top_name)) + '\n' + tikz_code
    list_nb_2 = [loigiai_nb_1]
    combined_nb = list(zip(list_nb_1, list_nb_2))
    random.shuffle(combined_nb)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    diag_choice = random.choice([(Ap + Cp, A + C, A + C + Cp + Ap, rA, rC), (Bp + Dp, B + D, B + D + Dp + Bp, rB, rD)])
    d_top, d_bot, d_quad, d_r1, d_r2 = diag_choice
    th_da_1_d = r'\True $%s \parallel %s$' % (top_e1, top_e2)
    th_da_1_s = r'$%s \parallel %s$' % (d_top, d_bot)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    th_da_1 = random.choice(list_th_da_1)
    list_th_1 = [th_da_1]
    loigiai_th_1 = (r'''Ta có $\begin{cases} (%s) \parallel (%s) \\ (%s) \cap (%s) = %s \\ (%s) \cap (%s) = %s \end{cases} \Rightarrow %s \parallel %s$. Mặt khác, vì $%s \parallel %s$ và $%s \neq %s$ nên tứ giác $%s$ không là hình bình hành, suy ra $%s$ không song song với $%s$.''' % (f1, f2, Q_name, f1, top_e1, Q_name, f2, top_e2, top_e1, top_e2, d_r1, d_r2, d_r1, d_r2, d_quad, d_top, d_bot))
    list_th_2 = [loigiai_th_1]
    combined_th = list(zip(list_th_1, list_th_2))
    random.shuffle(combined_th)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    vd_da_1_d = r'\True $%s$ là hình bình hành' % top_name
    vd_da_1_s = random.choice([r'Tứ giác $%s$ không phải là hình bình hành' % top_name, r'Tứ giác $%s$ chỉ có đúng một cặp cạnh đối song song' % top_name])
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    vd_da_1 = random.choice(list_vd_da_1)
    list_vd_1 = [vd_da_1]
    loigiai_vd_1 = (r'''Theo câu b), ta có $%s \parallel %s$ $(1)$. Tương tự, vì $(%s) \parallel (%s)$ nên $\begin{cases} (%s) \parallel (%s) \\ (%s) \cap (%s) = %s \\ (%s) \cap (%s) = %s \end{cases} \Rightarrow %s \parallel %s$ $(2)$. Từ $(1)$ và $(2)$ suy ra $%s$ là hình bình hành.''' % (top_e1, top_e2, f3, f4, f3, f4, Q_name, f3, top_e3, Q_name, f4, top_e4, top_e3, top_e4, top_name))
    list_vd_2 = [loigiai_vd_1]
    combined_vd = list(zip(list_vd_1, list_vd_2))
    random.shuffle(combined_vd)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    target_ray = random.choice([rA, rB, rC, rD])
    diag_plane_1 = A + C + Cp + Ap
    diag_plane_2 = B + D + Dp + Bp
    vdc_da_1_d = r'\True Gọi $%s$ và $%s$ lần lượt là giao điểm của hai đường chéo của $%s$ và $%s$. Khi đó $%s \parallel %s$' % (O, Op, base_name, top_name, OOp, target_ray)
    vdc_da_1_s = r'Gọi $%s$ và $%s$ lần lượt là giao điểm của hai đường chéo của $%s$ và $%s$. Khi đó $%s$ cắt $%s$' % (O, Op, base_name, top_name, OOp, target_ray)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    vdc_da_1 = random.choice(list_vdc_da_1)
    list_vdc_1 = [vdc_da_1]
    loigiai_vdc_1 = (r'''Ta có $%s = %s \cap %s$ và $%s = %s \cap %s$ nên $(%s) \cap (%s) = %s$. Xét hai mặt phẳng $(%s)$ và $(%s)$, ta có $\begin{cases} (%s) \cap (%s) = %s \\ %s \subset (%s),\, %s \subset (%s) \\ %s \parallel %s \end{cases} \Rightarrow %s \parallel %s \parallel %s$. Vì bốn nửa đường thẳng đôi một song song nhau nên $%s \parallel %s$.''' % (O, A + C, B + D, Op, Ap + Cp, Bp + Dp, diag_plane_1, diag_plane_2, OOp, diag_plane_1, diag_plane_2, diag_plane_1, diag_plane_2, OOp, rA, diag_plane_1, rB, diag_plane_2, rA, rB, OOp, rA, rB, OOp, target_ray))
    list_vdc_2 = [loigiai_vdc_1]
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))
    random.shuffle(combined_vdc)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)
        if 1 <= true_count <= 3:
            break
    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]
    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))
    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)
    content = ('\\begin{minipage}{\\textwidth} \n'
    '\\begin{ex}\n'+
    str(noidungcauhoi)+
    '\\choiceTFn \n'
    '{'+str(shuffled_answers_nb[0])+'}\n'
    '{'+str(shuffled_answers_th[0])+'}\n'
    '{'+str(shuffled_answers_vd[0])+'}\n'
    '{'+str(shuffled_answers_vdc[0])+'}\n'
    '\\loigiai{ \n'
    '\\begin{enumEX}[a)]{1} \n'
    '\\item '+str(shuffled_solutions_nb[0])+'\n'
    '\\item '+str(shuffled_solutions_th[0])+'\n'
    '\\item '+str(shuffled_solutions_vd[0])+'\n'
    '\\item '+str(shuffled_solutions_vdc[0])+'\n'
    '\\end{enumEX}} \n'
    '\\end{ex}\n \\end{minipage} \n\n')
    return content

