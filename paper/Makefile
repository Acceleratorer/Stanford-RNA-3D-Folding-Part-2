.PHONY: all figures clean
all:
	latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build -jobname=CS116_Stanford_RNA_3D_Folding main.tex
figures:
	python scripts/generate_figures.py
clean:
	latexmk -C -outdir=build -jobname=CS116_Stanford_RNA_3D_Folding main.tex
