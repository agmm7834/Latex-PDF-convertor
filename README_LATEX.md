# 📄 LaTeX → PDF Converter (Python)

Python yordamida LaTeX fayllarni PDF formatiga o'tkazish uchun to'liq qo'llanma va kod.

## 🚀 Tezkor boshlash

### 1. LaTeX o'rnatish (kerak!)

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install texlive-latex-base texlive-latex-extra
```

**macOS:**
```bash
brew install mactex
```

**Windows:**
- [MiKTeX](https://miktex.org/download) yoki [TeX Live](https://www.tug.org/texlive/) yuklab o'rnating

### 2. Python kutubxonalarini o'rnatish (ixtiyoriy)

```bash
# PyLaTeX - LaTeX'ni dasturiy yaratish uchun
pip install pylatex --break-system-packages
```

## 📝 3 xil usul

### Usul 1: Mavjud .tex faylni PDF ga o'tkazish

```python
from latex_to_pdf import latex_to_pdf_simple

# Eng sodda usul
latex_to_pdf_simple('my_document.tex')

# Boshqa papkaga saqlash
latex_to_pdf_simple('my_document.tex', output_dir='pdfs')
```

### Usul 2: LaTeX yaratish va darhol PDF ga o'tkazish

```python
# LaTeX kodni string sifatida yozish
latex_code = r"""
\documentclass{article}
\begin{document}
\title{Mening hujjatim}
\maketitle
Hello World!
\end{document}
"""

# Faylga yozish
with open('my_doc.tex', 'w') as f:
    f.write(latex_code)

# PDF ga o'tkazish
latex_to_pdf_simple('my_doc.tex')
```

### Usul 3: PyLaTeX bilan professional hujjat yaratish

```python
from pylatex import Document, Section, Subsection
from pylatex.utils import bold, italic

doc = Document()

with doc.create(Section('Kirish')):
    doc.append('Bu Python orqali yaratilgan hujjat.')
    doc.append(bold('Qalin matn'))

# PDF yaratish
doc.generate_pdf('output', clean_tex=True)
```

## 🎯 Foydalanish

### Terminal orqali

```bash
python latex_to_pdf.py
```

### Python dasturda

```python
import latex_to_pdf

# Variant 1
latex_to_pdf.latex_to_pdf_simple('example.tex')

# Variant 2
latex_to_pdf.create_simple_tex_and_convert()

# Variant 3 (PyLaTeX kerak)
latex_to_pdf.create_sample_latex_and_convert()
```

## 📂 Fayl strukturasi

```
.
├── latex_to_pdf.py      # Asosiy dastur
├── example.tex          # Misol LaTeX fayl
├── README.md            # Qo'llanma (bu fayl)
└── pdfs/                # PDF fayllar chiqadigan papka
```

## ⚙️ Funksiyalar

### `latex_to_pdf_simple(tex_file, output_dir=None)`

**Parametrlar:**
- `tex_file` (str): .tex fayl yo'li
- `output_dir` (str, optional): PDF chiqadigan papka

**Qaytaradi:**
- `True` - muvaffaqiyatli
- `False` - xatolik

**Misol:**
```python
success = latex_to_pdf_simple('document.tex', output_dir='output')
if success:
    print("PDF tayyor!")
```

### `clean_auxiliary_files(output_dir, basename)`

LaTeX kompilatsiyasidan qolgan yordamchi fayllarni o'chiradi (.aux, .log, .out, .toc).

## 🔧 Muammolarni hal qilish

### ❌ "pdflatex topilmadi" xatosi

**Yechim:** LaTeX distribution o'rnatilmagan.
```bash
# Ubuntu
sudo apt-get install texlive-latex-base

# macOS
brew install mactex
```

### ❌ "No such file or directory" xatosi

**Yechim:** .tex fayl yo'li noto'g'ri yoki fayl yo'q.
```python
# Tekshiring
import os
print(os.path.exists('my_file.tex'))
```

### ❌ Timeout xatosi

**Yechim:** LaTeX fayl juda murakkab yoki cheksiz siklda. Oddiy fayl bilan sinab ko'ring.

### ❌ Matematik formulalar ishlamayapti

**Yechim:** `amsmath` paketini qo'shing:
```latex
\usepackage{amsmath}
```

## 💡 Pro maslahatlar

### 1. Bir necha marta kompilatsiya (TOC, references uchun)

Ba'zi LaTeX hujjatlar (mundarija, adabiyotlar ro'yxati) 2 marta kompilatsiya qilishni talab qiladi:

```python
latex_to_pdf_simple('document.tex')
latex_to_pdf_simple('document.tex')  # 2-marta
```

### 2. Xatoliklarni ko'rish

```python
import subprocess

result = subprocess.run(
    ['pdflatex', 'document.tex'],
    capture_output=True,
    text=True
)

print(result.stdout)  # Batafsil log
print(result.stderr)  # Xatoliklar
```

### 3. Ko'p fayllarni bir vaqtda o'tkazish

```python
from pathlib import Path

tex_files = Path('.').glob('*.tex')

for tex_file in tex_files:
    print(f"Converting: {tex_file}")
    latex_to_pdf_simple(tex_file, output_dir='pdfs')
```

## 📚 Qo'shimcha paketlar

Agar murakkab hujjatlar kerak bo'lsa:

```bash
# To'liq LaTeX distribution
sudo apt-get install texlive-full

# Faqat kerakli paketlar
sudo apt-get install texlive-latex-recommended
sudo apt-get install texlive-fonts-recommended
```

## 🎨 LaTeX paketlari

Hujjatda ishlatish uchun:

```latex
\usepackage[utf8]{inputenc}   % UTF-8 belgilar
\usepackage[T1]{fontenc}       % Fontlar
\usepackage{amsmath}           % Matematik formulalar
\usepackage{graphicx}          % Rasmlar
\usepackage{hyperref}          % Havolalar
\usepackage{xcolor}            % Ranglar
```

## 🔗 Foydali havolalar

- [LaTeX documentation](https://www.latex-project.org/help/documentation/)
- [Overleaf tutorials](https://www.overleaf.com/learn)
- [PyLaTeX docs](https://jeltef.github.io/PyLaTeX/current/)
- [LaTeX templates](https://www.latextemplates.com/)

## 📄 Litsenziya

MIT License - istalgan maqsadda erkin foydalaning.

---

**Happy LaTeX coding! 📝✨**
