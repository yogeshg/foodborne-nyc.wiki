# Todo

## Tasks

* [x] 0: Lowercase & New `beutil.py` & `historical_unbiased.xlsx`
* [ ] 1: Rerun Twitter Baselines (~1 day)
* [x] 2: Rerun Yelp & Twitter HP Search (~2 days)
* [ ] 3: Test best Yelp & Twitter CNNs (~1 day)
  - No retrain
  - Output actual probs with `predict_proba`
    ```py
    CNN(nn.Module)
    .
    .
    .
    def predict_proba(x):
      // wrap in pytorch vars
      logits = self.forward(...)
      class_probs = zip(1-logits, logits)
      return softmax(class_probs).numpy()
    ```
* [x] 4: CNN inspection / visualisation (~2 days) (1 done 1 left)
  - Attention vizs on 5 true positives, 5 fn, 5 fp, 5 tn
  - for Twitter & Yelp
* [ ] 5: Write report (about steps 1 - 4) (has to be parallel)

## Report

* [ ] 1. Tasks &  Description
  - [ ] # train & test
  - [ ] label distribution
  - [ ] hist of doc lengths
  - [ ] vocab sizes
* [ ] 2. Twitter Baseline Results
  - [ ] Table of numbers
  - [ ] Best Baselines
  - [ ] Some choice (^) figure
  - [ ] "refer to notebook.pdf for fall results / figs" & also link to Yelp paper
* [ ] 3. NN
  - [x] Word embeddings & unseen words via word2vec (mention Glove)
  - [x] Describe CNN (+Math def)
  - [x] Analogy to soft ngrams as motivation
  - [x] Gets around sparsity -> larger n possible
  - [ ] Dropout & weight decay & Early stopping = Regularisation
* [ ] 4. HP search & Train / Eval Metrics:
  - [ ] Metrics -> see "metrics_derivations.pdf" (in Appendix)
  - [x] HP search space (Grid Search in Fall)
    + Mention invalidated Spring experiments
  - [x] Best resulting Model hyperparameters
  - [x] Grid Results table & interpretation
* [ ] 5. Official Tests of Best Biased, Gold, Silver for Yelp & Twitter
  - [ ] Just like baseline results
* [ ] 6. Model inspection
  - [x] Intuition & formula
  - [ ] Confusion matrix examples (see (4)) from todos
* [ ] 7. Conclusion

