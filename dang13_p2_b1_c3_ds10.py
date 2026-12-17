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
from decimal import Decimal

def bt_dang13_p2_b1_c3_ds10(self):
    # Khai báo biến
    # Danh sách các bộ số (x1, d1, x2, d2) đảm bảo tính toán đẹp ra số thập phân hữu hạn
    ds_bo_so = [
        (150, Decimal('0.6'), 80, Decimal('0.24')),
        (100, Decimal('0.4'), 50, Decimal('0.15')),
        (200, Decimal('0.8'), 120, Decimal('0.36')),
        (120, Decimal('0.6'), 60, Decimal('0.18')),
        (250, Decimal('1.0'), 100, Decimal('0.30')),
        (150, Decimal('0.45'), 80, Decimal('0.32')),
        (160, Decimal('0.8'), 90, Decimal('0.27'))
    ]
    x1, d1, x2, d2 = random.choice(ds_bo_so)

    dec_x1 = Decimal(str(x1))
    dec_x2 = Decimal(str(x2))

    # Tính sai số tương đối delta và phần trăm
    delta1 = d1 / dec_x1
    delta2 = d2 / dec_x2
    pct1 = delta1 * Decimal('100')
    pct2 = delta2 * Decimal('100')

    # Định dạng hiển thị dấu phẩy theo chuẩn Việt Nam
    str_d1 = f"{d1}".replace('.', ',')
    str_delta1 = f"{delta1}".replace('.', ',')
    str_pct1 = f"{pct1}".replace('.', ',')

    str_d2 = f"{d2}".replace('.', ',')
    str_delta2 = f"{delta2}".replace('.', ',')
    str_pct2 = f"{pct2}".replace('.', ',')

    # Giá trị gây nhiễu cho phần trăm
    str_pct1_sai = f"{pct1 * Decimal('2')}".replace('.', ',')
    str_pct2_sai = f"{pct2 * Decimal('2')}".replace('.', ',')

    # Nội dung câu hỏi
    noidungcauhoi = '''Hai phương pháp đo cho kết quả $x_1 = %s \\pm %s, x_2 = %s \\pm %s$.''' % (latex(x1), str_d1, latex(x2), str_d2)

    ######################################################################## Nhận biết ############################################
    # Các đáp án
    nb_da_1_d = '\\True Cận trên sai số tương đối của phương pháp thứ nhất là $%s\\%%$' % str_pct1
    nb_da_1_s = 'Cận trên sai số tương đối của phương pháp thứ nhất là $%s\\%%$' % str_pct1_sai
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    # Nội dung lời giải
    loigiai_nb_1 = (
        '''Cận trên sai số tương đối của phương pháp thứ nhất là $\\delta_1 \\le \\dfrac{%s}{%s} = %s$, tức $%s\\%%$.'''
        % (str_d1, latex(x1), str_delta1, str_pct1)
    )

    # Đưa các lời giải vào danh sách lời giải
    list_nb_2 = [loigiai_nb_1]

    ######################################################################## Thông hiểu ############################################
    # Các đáp án
    th_da_1_d = '\\True Cận trên sai số tương đối của phương pháp thứ hai là $%s\\%%$' % str_pct2
    th_da_1_s = 'Cận trên sai số tương đối của phương pháp thứ hai là $%s\\%%$' % str_pct2_sai
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    # Nội dung lời giải
    loigiai_th_1 = (
        '''Cận trên sai số tương đối của phương pháp thứ hai là $\\delta_2 \\le \\dfrac{%s}{%s} = %s$, tức $%s\\%%$.'''
        % (str_d2, latex(x2), str_delta2, str_pct2)
    )

    # Đưa các lời giải vào danh sách lời giải
    list_th_2 = [loigiai_th_1]

    ######################################################################## Vận dụng ############################################
    # Các đáp án
    if delta1 > delta2:
        vd_da_1_d = '\\True Phương pháp thứ hai chính xác hơn xét theo sai số tương đối'
        vd_da_1_s = 'Phương pháp thứ nhất chính xác hơn xét theo sai số tương đối'
        loigiai_vd_1 = (
            '''Vì $%s\\%% < %s\\%%$ nên phương pháp thứ hai có sai số tương đối nhỏ hơn, do đó chính xác hơn xét theo sai số tương đối.'''
            % (str_pct2, str_pct1)
        )
    else:
        vd_da_1_d = '\\True Phương pháp thứ nhất chính xác hơn xét theo sai số tương đối'
        vd_da_1_s = 'Phương pháp thứ hai chính xác hơn xét theo sai số tương đối'
        loigiai_vd_1 = (
            '''Vì $%s\\%% < %s\\%%$ nên phương pháp thứ nhất có sai số tương đối nhỏ hơn, do đó chính xác hơn xét theo sai số tương đối.'''
            % (str_pct1, str_pct2)
        )

    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    # Đưa các lời giải vào danh sách lời giải
    list_vd_2 = [loigiai_vd_1]

    ######################################################################## Vận dụng cao ############################################
    # Các đáp án
    vdc_da_1_d = '\\True Không thể chỉ dựa vào so sánh $%s > %s$ để kết luận phương pháp thứ nhất chính xác hơn' % (str_d1, str_d2)
    vdc_da_1_s = 'Vì $%s > %s$ nên phương pháp thứ nhất chắc chắn chính xác hơn' % (str_d1, str_d2)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    # Nội dung lời giải
    loigiai_vdc_1 = (
        '''Để so sánh độ chính xác của hai phép đo có quy mô giá trị đo khác nhau ($%s$ và $%s$), ta phải căn cứ vào sai số tương đối chứ không thể chỉ so sánh hai sai số tuyệt đối $%s$ và $%s$.'''
        % (latex(x1), latex(x2), str_d1, str_d2)
    )

    # Đưa các lời giải vào danh sách lời giải
    list_vdc_2 = [loigiai_vdc_1]

    ######################################################################## Chọn và kiểm tra đáp án ############################################
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    # Lặp đến khi đáp án có từ 1 đến 3 đúng
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)

        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)

        if 1 <= true_count <= 3:
            break

    # Gán lại vào list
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

    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(shuffled_answers_nb[0]) + '}\n'
        '{' + str(shuffled_answers_th[0]) + '}\n'
        '{' + str(shuffled_answers_vd[0]) + '}\n'
        '{' + str(shuffled_answers_vdc[0]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
        '\\item ' + str(shuffled_solutions_th[0]) + '\n'
        '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
        '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
        '\\end{enumEX}} \n'
        '\\end{ex}\n \\end{minipage}\n\n')
    return content
    