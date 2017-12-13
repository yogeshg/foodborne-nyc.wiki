* [ ] 0: Lowercase & New `beutil.py` & `historical_unbiased.xlsx`
* [ ] 1: Rerun Twitter Baselines (~1 day)
* [ ] 2: Rerun Yelp & Twitter HP Search (~2 days)
* [ ] 3: Test best Yelp & Twitter CNNs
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
* [ ] 4: CNN inspection / visualisation
  - Attention vizs on 5 true positives, 5 fn, 5 fp, 5 tn
  - for Twitter & Yelp
* [ ] 5: Write report (about steps 1 - 4) (has to be parallel)

