"""
LaTeX faylni PDF ga o'tkazish uchun Python skript

Bu skript LaTeX (.tex) faylni PDF formatiga o'tkazadi.
2 usul bilan ishlaydi:
1. subprocess orqali pdflatex ishlatish (eng tez va sodda)
2. pylatex kutubxonasi bilan (kod orqali LaTeX yaratish va compile qilish)
"""

import subprocess
import os
from pathlib import Path


# ============================================
# USUL 1: Mavjud .tex faylni PDF ga o'tkazish
# ============================================

def latex_to_pdf_simple(tex_file, output_dir=None):
    """
    LaTeX faylni PDF ga o'tkazadi (pdflatex kerak)
    
    Args:
        tex_file: .tex fayl yo'li
        output_dir: PDF chiqadigan papka (agar None bo'lsa, tex fayl bilan bir joyda)
    
    Returns:
        True - muvaffaqiyatli
        False - xatolik
    """
    tex_path = Path(tex_file)
    
    if not tex_path.exists():
        print(f"❌ Fayl topilmadi: {tex_file}")
        return False
    
    if not tex_path.suffix == '.tex':
        print(f"❌ Bu .tex fayl emas: {tex_file}")
        return False
    
    # Output papkani aniqlash
    if output_dir is None:
        output_dir = tex_path.parent
    else:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
    
    try:
        print(f"📝 Kompilatsiya boshlanmoqda: {tex_path.name}")
        
        # pdflatex ni ishga tushirish
        result = subprocess.run(
            ['pdflatex', '-interaction=nonstopmode', f'-output-directory={output_dir}', str(tex_path)],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            pdf_file = output_dir / tex_path.with_suffix('.pdf').name
            print(f"✅ PDF yaratildi: {pdf_file}")
            
            # Yordamchi fayllarni o'chirish (.aux, .log)
            clean_auxiliary_files(output_dir, tex_path.stem)
            return True
        else:
            print(f"❌ Xatolik yuz berdi:")
            print(result.stderr)
            return False
            
    except FileNotFoundError:
        print("❌ pdflatex topilmadi. Uni o'rnatish kerak:")
        print("   Ubuntu/Debian: sudo apt-get install texlive-latex-base")
        print("   macOS: brew install mactex")
        print("   Windows: MiKTeX yoki TeX Live o'rnating")
        return False
    except subprocess.TimeoutExpired:
        print("❌ Timeout: Kompilatsiya juda uzoq davom etdi")
        return False
    except Exception as e:
        print(f"❌ Kutilmagan xatolik: {e}")
        return False


def clean_auxiliary_files(output_dir, basename):
    """Yordamchi fayllarni o'chirish"""
    extensions = ['.aux', '.log', '.out', '.toc']
    for ext in extensions:
        aux_file = output_dir / f"{basename}{ext}"
        if aux_file.exists():
            aux_file.unlink()
            print(f"🗑️  O'chirildi: {aux_file.name}")


# ============================================
# USUL 2: PyLaTeX bilan LaTeX yaratish va PDF ga o'tkazish
# ============================================

def create_sample_latex_and_convert():
    """
    PyLaTeX kutubxonasi bilan LaTeX document yaratish va PDF ga o'tkazish
    
    PyLaTeX o'rnatish: pip install pylatex --break-system-packages
    """
    try:
        from pylatex import Document, Section, Subsection, Command
        from pylatex.utils import italic, bold, NoEscape
    except ImportError:
        print("❌ PyLaTeX o'rnatilmagan!")
        print("O'rnatish: pip install pylatex --break-system-packages")
        return False
    
    # Document yaratish
    doc = Document()
    
    # Sarlavha qo'shish
    doc.preamble.append(Command('title', 'Python bilan LaTeX'))
    doc.preamble.append(Command('author', 'Python Developer'))
    doc.preamble.append(Command('date', NoEscape(r'\today')))
    doc.append(NoEscape(r'\maketitle'))
    
    # Bo'limlar qo'shish
    with doc.create(Section('Kirish')):
        doc.append('Bu Python orqali yaratilgan LaTeX document.')
        doc.append('\n\n')
        doc.append(bold('PyLaTeX'))
        doc.append(' kutubxonasi orqali dasturiy yo\'l bilan ')
        doc.append(italic('LaTeX'))
        doc.append(' fayllar yaratish mumkin.')
    
    with doc.create(Section('Misol')):
        with doc.create(Subsection('Matematik formulalar')):
            doc.append(NoEscape(r'Einstein tenglamasi: $E = mc^2$'))
            doc.append('\n\n')
            doc.append(NoEscape(r'Quadratik tenglama: $ax^2 + bx + c = 0$'))
    
    # PDF ga saqlash
    try:
        output_file = 'sample_document'
        doc.generate_pdf(output_file, clean_tex=True)
        print(f"✅ PDF yaratildi: {output_file}.pdf")
        return True
    except Exception as e:
        print(f"❌ PDF yaratishda xatolik: {e}")
        return False


# ============================================
# USUL 3: Oddiy .tex fayl yaratish va PDF ga o'tkazish
# ============================================

def create_simple_tex_and_convert():
    """Oddiy LaTeX fayl yaratish va PDF ga o'tkazish"""
    
    latex_content = r"""\documentclass{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}

\title{Python bilan LaTeX}
\author{Python Developer}
\date{\today}

\begin{document}

\maketitle

\section{Kirish}

Bu Python orqali yaratilgan oddiy LaTeX document.

\section{Xususiyatlar}

\begin{itemize}
    \item Oddiy LaTeX sintaksisi
    \item Python orqali yaratish
    \item PDF ga avtomatik o'tkazish
\end{itemize}

\section{Matematik formulalar}

Einstein tenglamasi:
\[
E = mc^2
\]

Quadratik tenglama:
\[
ax^2 + bx + c = 0
\]

\end{document}
"""
    
    # .tex fayl yaratish
    tex_file = 'simple_document.tex'
    with open(tex_file, 'w', encoding='utf-8') as f:
        f.write(latex_content)
    
    print(f"📄 LaTeX fayl yaratildi: {tex_file}")
    
    # PDF ga o'tkazish
    success = latex_to_pdf_simple(tex_file)
    
    # .tex faylni o'chirish (ixtiyoriy)
    # if success:
    #     os.remove(tex_file)
    
    return success


# ============================================
# Asosiy dastur
# ============================================

if __name__ == '__main__':
    print("=" * 50)
    print("LaTeX → PDF Converter")
    print("=" * 50)
    print()
    
    # VARIANT 1: Mavjud .tex faylni PDF ga o'tkazish
    print("1️⃣  Mavjud .tex faylni PDF ga o'tkazish:")
    print("-" * 50)
    
    # Agar sizda tayyor .tex fayl bo'lsa:
    # latex_to_pdf_simple('my_document.tex')
    
    # VARIANT 2: Oddiy LaTeX yaratish va o'tkazish
    print("\n2️⃣  Oddiy LaTeX yaratish va PDF ga o'tkazish:")
    print("-" * 50)
    create_simple_tex_and_convert()
    
    # VARIANT 3: PyLaTeX bilan (kutubxona kerak)
    print("\n3️⃣  PyLaTeX bilan professional document:")
    print("-" * 50)
    # create_sample_latex_and_convert()  # PyLaTeX o'rnatilgan bo'lsa
    
    print("\n" + "=" * 50)
    print("✅ Tayyor!")
    print("=" * 50)
