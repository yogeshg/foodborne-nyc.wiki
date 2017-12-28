TARGETS = $(patsubst %.md,%.tex,$(wildcard sections/*.md))
EXISTING_TARGETS := $(strip $(foreach f,$(TARGETS),$(wildcard $(f))))

CMD=pdflatex
OUTDIR=./output
FLAGS=--output-directory=$(OUTDIR)

all: $(TARGETS)

%.tex: %.md
	echo pandoc --to latex --from markdown -o $@ $<

%.pdf: %.tex *.tex
	pdflatex --output-directory=$(OUTDIR) $<
	cp $(OUTDIR)/$@ $@

%.txt: %.tex *.tex
	pandoc -f latex -t plain $< > $@

about:
	@echo "Targets: " $(TARGETS)
	@echo "Existing Targets: " $(EXISTING_TARGETS)

clean:
ifneq ($(EXISTING_TARGETS),)
	rm $(EXISTING_TARGETS)
endif

