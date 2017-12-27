## Grid Search

We did a grid search to find the best number of `filters` and `kernel_sizes` and the results are presented in [this sheet](https://docs.google.com/a/columbia.edu/spreadsheets/d/e/2PACX-1vT2O7q4hssqXEPGOWuNMW5Mm3xQlZz2-qSurj1abcdYaNMdhysfMSGONq0LGCxgl3k1WsJdlnxiiQjb/pubhtml). Other parameters are fixed.
* `pooling='max'`
* `finetune=False`

```
                            val_f1                                         \
                 first_gt_avg_top5 first_gt_avg_top10  avg_top5 avg_top10   
dataset                                                                     
0.twitter.gold            0.712074           0.711656  0.710144  0.704493   
1.twitter.silver          0.702703           0.696429  0.698210  0.695530   
2.twitter.biased          0.728916           0.727794  0.728377  0.722752   
3.yelp.gold               0.882440           0.880121  0.881032  0.879250   
4.yelp.silver             0.847267           0.844480  0.846489  0.843961   
5.yelp.biased             0.876623           0.874299  0.874313  0.872803   

                                                                               \
                   average                                               top5   
dataset                                                                         
0.twitter.gold    0.691511  [0.702380959669, 0.709876555472, 0.71165641751...   
1.twitter.silver  0.682839  [0.696428583314, 0.696428583314, 0.69669665920...   
2.twitter.biased  0.704279  [0.723756919504, 0.727793678679, 0.72886299352...   
3.yelp.gold       0.864979  [0.88012137642, 0.880531009957, 0.880789661868...   
4.yelp.silver     0.834635  [0.844480251587, 0.846215132125, 0.84683239615...   
5.yelp.biased     0.859193  [0.872785827359, 0.873469419279, 0.87429943053...   

                                                                     
                                                              top10  
dataset                                                              
0.twitter.gold    [0.697530851102, 0.697819274215, 0.69794717717...  
1.twitter.silver  [0.690909101998, 0.69208211421, 0.69253727951,...  
2.twitter.biased  [0.710982654801, 0.716253468169, 0.71910113394...  
3.yelp.gold       [0.875659380647, 0.875748463203, 0.87692308251...  
4.yelp.silver     [0.839840608605, 0.839933979314, 0.84118115390...  
5.yelp.biased     [0.870550146987, 0.870759331006, 0.87120590368...  

```

## Star Search
Click through the tabs
[on google sheets](https://docs.google.com/a/columbia.edu/spreadsheets/d/e/2PACX-1vROW-WrRlRNC5N8rDP-ln_gSu6eNpECwgq-qyjmt1xL6myQOIRZANDXGrTIGv_yU39FR7_ub-Nfz1EW/pubhtml)
to see the results for:
 * kernel_sizes
 * num_filters
 * pooling
 * finetuning