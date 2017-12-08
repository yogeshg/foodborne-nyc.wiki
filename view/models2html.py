import sys

def main(fname):
	start=''\
	'loss|f1|aupr|experiment\n'\
	'----|--|----|----------'
	row_format = ''\
	'![](view/{identifier}/loss.png)|'\
	'![](view/{identifier}/f1.png)|'\
	'![](view/{identifier}/aupr.png)|'\
	'{params}'\
	''
	end = """"""
	models = []
	with open(fname, 'r') as f:
		for l in f:
			# print l
			(identifier, params) = l.strip().split('|')
			# params = float(params.replace(',', ''))
			models.append( (params, identifier) )
	models.sort()
	print start
	for m in models:
		print row_format.format(params=m[0], identifier=m[1])
	print end

main(sys.argv[1])
