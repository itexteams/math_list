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
from decimal import Decimal, ROUND_HALF_UP

def bt_dang11_p2_b1_c3_ds10(self):
    # Khai báo biến
    # Tạo số gần đúng có 5 chữ số với hàng chục d thuộc khoảng (10; 100] => làm tròn đến hàng trăm
    hang_nghin = random.randint(30, 85)
    hang_tram = random.randint(1, 9)
    hang_chuc = random.randint(1, 8)
    hang_don_vi = random.randint(1, 9)

    a = hang_nghin * 1000 + hang_tram * 100 + hang_chuc * 10 + hang_don_vi
    d = random.choice([30, 40, 50, 60, 70])

    # Làm tròn đến hàng trăm (quy tròn thích hợp vì 10 < d <= 100)
    dec_a = Decimal(str(a))
    so_quy_tron_tram = int(dec_a.quantize(Decimal('1E2'), rounding=ROUND_HALF_UP))
    so_quy_tron_chuc = int(dec_a.quantize(Decimal('1E1'), rounding=ROUND_HALF_UP))

    # Giá trị sai cho câu b
    so_quy_tron_tram_sai = so_quy_tron_tram + 100 if hang_chuc < 5 else so_quy_tron_tram - 100

    # Nội dung câu hỏi
    noidungcauhoi = '''Cho số gần đúng $a = %s, d = %s$.''' % (latex(a), latex(d))

    ######################################################################## Nhận biết ############################################
    # Các đáp án
    nb_da_1_d = '\\True Theo quy tắc của bài học, nên làm tròn $a$ đến hàng trăm'
    nb_da_1_s = 'Theo quy tắc của bài học, nên làm tròn $a$ đến hàng chục'
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]

    # Nội dung lời giải
    loigiai_nb_1 = (
        '''Vì độ chính xác $d = %s$ ở hàng chục ($10 < %s \\le 100$) nên theo quy tắc của bài học, ta làm tròn số gần đúng $a$ đến hàng trăm.'''
        % (latex(d), latex(d))
    )

    # Đưa các lời giải vào danh sách lời giải
    list_nb_2 = [loigiai_nb_1]

    ######################################################################## Thông hiểu ############################################
    # Các đáp án
    th_da_1_d = '\\True Số quy tròn thích hợp là $%s$' % latex(so_quy_tron_tram)
    th_da_1_s = 'Số quy tròn thích hợp là $%s$' % latex(so_quy_tron_tram_sai)
    list_th_da_1 = [th_da_1_d, th_da_1_s]

    # Nội dung lời giải
    loigiai_th_1 = (
        '''Làm tròn số $%s$ đến hàng trăm ta xét chữ số hàng chục là $%s$, do đó số quy tròn là $%s$.'''
        % (latex(a), latex(hang_chuc), latex(so_quy_tron_tram))
    )

    # Đưa các lời giải vào danh sách lời giải
    list_th_2 = [loigiai_th_1]

    ######################################################################## Vận dụng ############################################
    # Các đáp án
    vd_da_1_d = '\\True Làm tròn đến hàng chục được $%s$' % latex(so_quy_tron_chuc)
    vd_da_1_s = 'Làm tròn đến hàng chục được $%s$' % latex(so_quy_tron_chuc + 10)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]

    # Nội dung lời giải
    loigiai_vd_1 = (
        '''Chữ số ở hàng đơn vị là $%s$, nên khi làm tròn số $%s$ đến hàng chục ta được $%s$.'''
        % (latex(hang_don_vi), latex(a), latex(so_quy_tron_chuc))
    )

    # Đưa các lời giải vào danh sách lời giải
    list_vd_2 = [loigiai_vd_1]

    ######################################################################## Vận dụng cao ############################################
    # Các đáp án
    vdc_da_1_d = '\\True Theo độ chính xác đã cho, không bắt buộc phải giữ nguyên tất cả chữ số của $%s$' % latex(a)
    vdc_da_1_s = 'Theo độ chính xác đã cho, bắt buộc phải giữ nguyên tất cả chữ số của $%s$' % latex(a)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]

    # Nội dung lời giải
    loigiai_vdc_1 = (
        '''Vì độ chính xác là $d = %s$ nên các chữ số ở hàng đơn vị và hàng chục không còn đáng tin cậy hoàn toàn, ta nên làm tròn số đến hàng trăm chứ không bắt buộc phải giữ nguyên tất cả các chữ số.'''
        % (latex(d))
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
        '\\end{ex}\n \\end{minipage}\n\n' )
    return content
    