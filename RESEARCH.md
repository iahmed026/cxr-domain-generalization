# Draft protocol
Does training with mild contrast augmentation improve external pneumonia AUROC
over the same backbone and training schedule without augmentation?

Before training, document provenance, usage rights, age group, projection, label definitions,
uncertain-label handling and negative class for each site. Avoid overlapping NIH and RSNA
collections as independent hospitals. Check duplicate images and patients across partitions.
Separate TB from pneumonia. Document changes in population and labeling as confounders.

Choose the backbone by source validation AUROC. Compare matched runs with identical splits
and seeds. Choose thresholds on source validation by maximum balanced accuracy and lock
before evaluating internal and independent external tests. No target data for fitting.
Report AUROC, accuracy, sensitivity, specificity, class counts and internal minus external gaps.
Estimate 95% intervals for matched external differences by paired patient bootstrap.
Review representative errors with Grad-CAM as exploratory evidence only.
