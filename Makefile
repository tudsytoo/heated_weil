SOURCES := $(wildcard papers/*.tex)
PDFS := $(patsubst papers/%.tex,pdf/%.pdf,$(SOURCES))
.PHONY: all check
all: $(PDFS)
pdf/%.pdf: papers/%.tex $(wildcard figures/*.pdf)
	@mkdir -p build pdf
	@for pass in 1 2 3 4; do pdflatex -halt-on-error -interaction=nonstopmode -output-directory=build "$<" >build/$*.stdout || { tail -18 build/$*.stdout; exit 1; }; done
	cp build/$*.pdf $@
check:
	@mkdir -p results
	@set -e; for f in checks/*.py; do echo "$$f"; PYTHONDONTWRITEBYTECODE=1 python3 "$$f" > "results/$$(basename "$$f" .py).txt"; done

.PHONY: verify packages
verify packages: all
	python3 edition.py $(if $(filter packages,$@),--packages,)
