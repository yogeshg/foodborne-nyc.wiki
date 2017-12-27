## Grid Search

We did a grid search to find the best number of `filters` and `kernel_sizes` and the results are presented in [this sheet](https://docs.google.com/a/columbia.edu/spreadsheets/d/e/2PACX-1vT2O7q4hssqXEPGOWuNMW5Mm3xQlZz2-qSurj1abcdYaNMdhysfMSGONq0LGCxgl3k1WsJdlnxiiQjb/pubhtml). Other parameters are fixed.
* `pooling='max'`
* `finetune=False`

```
                                                  dirname     kernel_sizes  filters  val_precision  val_recall    val_f1  val_aupr  num_params
dataset                                                                                                                                       
0.twitter.gold   14   data/results/20171217_020721_811949           [1, 2]       75       0.732919    0.674286  0.702381  0.772834         NaN
1.twitter.silver 151  data/results/20171217_175028_811949  [1, 2, 3, 4, 5]      100       0.740506    0.668571  0.702703  0.771242         NaN
2.twitter.biased 62   data/results/20171217_022127_811949           [1, 2]       75       0.700535    0.748571  0.723757  0.757566         NaN
3.yelp.gold      90   data/results/20171217_061943_811949  [1, 2, 3, 4, 5]       20       0.833799    0.932813  0.880531  0.937467         NaN
4.yelp.silver    162  data/results/20171217_195647_811949  [1, 2, 3, 4, 5]       75       0.798496    0.900000  0.846215  0.906073         NaN
5.yelp.biased    164  data/results/20171217_203244_811949  [1, 2, 3, 4, 5]       50       0.828528    0.925424  0.874299  0.923910         NaN

```

## Star Search
Click through the tabs
[on google sheets](https://docs.google.com/a/columbia.edu/spreadsheets/d/e/2PACX-1vROW-WrRlRNC5N8rDP-ln_gSu6eNpECwgq-qyjmt1xL6myQOIRZANDXGrTIGv_yU39FR7_ub-Nfz1EW/pubhtml)
to see the results for:
 * kernel_sizes
 * num_filters
 * pooling
 * finetuning