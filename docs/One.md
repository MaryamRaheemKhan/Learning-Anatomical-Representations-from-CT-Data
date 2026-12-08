
## 2026-12-08 (Phase 0)
Goal: environment, repo scaffold, data check, first look at a liver.
Done:
Observed:
Environment:

## 2026-12-08 (Phase 1)
Goal: audit, cohort selection, split, preprocessing for liver (small dev set).
Funnel:
                     step  n_remaining
             all subjects          102
            organ present           96
            not truncated           69
largest component >= 0.95           69
Spacing:
Exclusion rules + reasons:
Crosstab observations:
Volume check (rel_diff):
Max crop shape:
Open questions:

## 2026-12-08 (Phase 2)
Goal: PCA shape model on SDFs, translation-only alignment, 3.0 mm grid 128^3.
Grid volume check:
Compactness (modes for 80/90/95%):
What modes 1-3 look like:
LOO generalization:
     dice          assd           hd95             hd        
     mean    std   mean    std    mean    std    mean     std
k                                                            
0   0.748  0.065  9.799  2.804  29.101  7.774  47.468  13.633
1   0.773  0.061  8.689  2.218  27.108  6.954  45.739  12.425
2   0.792  0.048  7.859  1.661  24.317  5.220  42.087  11.044
3   0.804  0.047  7.295  1.615  22.248  4.925  39.161  10.074
5   0.832  0.039  6.185  1.287  19.285  4.169  36.562   9.850
10  0.855  0.029  5.241  0.905  16.190  2.883  31.995   6.082
20  0.868  0.031  4.637  0.892  13.992  3.073  29.849   6.771
40  0.877  0.032  4.149  0.788  12.362  2.360  26.913   5.237
65  0.881  0.029  3.855  0.652  11.030  1.914  25.517   4.885
Specificity / plausibility:
Open questions:
