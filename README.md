# How do differences in CRE activity between related cell types influence cellular identity and lineage differentiation?

**Team:** Sina Berthold, Ronja Hornschuh, Ansgar Jahn & Jannik Maurus
**Supervisor** Dr. Alexander Sasse
**Tutor** Simon Westermann

---

## Abstract

Using paired ATAC-seq and RNA-seq data from the ImmGen consortium, we demonstrate that enhancers exhibit significantly
greater chromatin accessibility variability across ILC subtypes than promoters.
Correlation-based CRE–gene mapping reliably links ATAC-seq peaks to gene expression, and reveals that ILC-specific genes are predominantly associated with enhancer elements rather than promoters.
Together, these findings support a model in which differential enhancer activity, rather than promoter usage, underlies ILC lineagespecific
gene expression programs.

---

## Part 1 — Chromatin Landscape: Differences and Similarities Across Immune Cells

### 1.1 Quality Control
| Notebook | Description | Result |
|----------|-------------|--------|
| [1_1_A](Notebooks/1_Aufgabe/1_1_QC/Aufgabe_1_1_A.ipynb) | OCR signal distribution across cell types | Signal distributions are consistent across cell types |
| [1_1_B](Notebooks/1_Aufgabe/1_1_QC/Aufgabe_1_1_B.ipynb) | Signal vs. sequencing depth / QC metrics | No systematic bias detected |
| [1_1_C](Notebooks/1_Aufgabe/1_1_QC/Aufgabe_1_1_C.ipynb) | Cell type exclusion criteria | No cell types required exclusion |
| [1_1_D](Notebooks/1_Aufgabe/1_1_QC/Aufgabe_1_1_D.ipynb) | Normalization assessment | Data quality confirmed; no additional normalization required |

> **Conclusion:** Re-analysis confirmed the high data quality reported by Yoshida et al. — consistent signal distributions across cell types with no systematic biases requiring additional normalization or sample exclusion.

---

### 1.2 Signal Variability Across CREs
| Notebook | Description | Result |
|----------|-------------|--------|
| [1_2_A](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe_1_2_A.ipynb) | Peak filtering by signal | Low-signal peaks filtered via two-sided T-test (p < 0.025 / p > 0.975) |
| [1_2_B](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe_1_2_B.ipynb) | Promoter vs. enhancer accessibility signature | Promoters show high signal / low variance; enhancers show high variance |
| [1_2_B all cells](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe1_2_B_all_cells.ipynb) | Signal variability across all cell types | Enhancers significantly more variable than promoters (Mann-Whitney U, p = 5.87e-14) |
| [1_2_C](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe_1_2_C.ipynb) | Accessibility vs. TSS distance | Signal peaks at TSS and decays with distance |
| [1_2_D](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe_1_2_D.ipynb) | Intronic vs. intergenic enhancers | Intronic and intergenic enhancers show similar signal distributions |

> **Conclusion:** Enhancers exhibit significantly higher cross-cell-type variability than promoters, suggesting that enhancer activity — not promoter accessibility — drives lineage-specific chromatin differences.

---

### 1.3 Cell Type Clustering
| Notebook | Description | Result |
|----------|-------------|--------|
| [Data Cleanup / PCA](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/Datacleanup_PCA.ipynb) | Data preprocessing and full PCA | 38 PCs explain ~75% of variance |
| [1_3_A](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/1_3_A_ATAC-seq_Clustering.ipynb) | PCA + K-Means clustering | K-Means on PCA-reduced data separates major immune lineages |
| [1_3_B](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/1_3_B_Lineage_reconstruction.ipynb) | Hierarchical clustering / dendrogram | Ward linkage dendrogram recapitulates ImmGen lineage tree |
| [1_3_C](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/1_3_C_PCA_Optmisation.ipynb) | PCA optimisation & similarity metrics | Top-variance OCRs improve lineage separation |
| [1_3_extra](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/1_3_extra.ipynb) | Clustering restricted to CREs only | CRE-only clustering also recapitulates lineage relationships |

> **Conclusion:** PCA of ATAC-seq signal across all immune cell types reveals clear separation of major lineages. Hierarchical clustering partly recapitulates the known ILC lineage tree from Yoshida et al. Restricting to top-variance peaks further improves lineage separation, confirming that cell-type-specific chromatin accessibility is concentrated in a subset of highly variable CREs.

---

### 1.4 CRE Classification
| Notebook | Description | Result |
|----------|-------------|--------|
| [1_4_A](Notebooks/1_Aufgabe/1_4_CRE_Classification/1_4_A_Classes%20new.ipynb) | CRE classification by TSS distance | Peaks classified into promoter_1kb, promoter_2kb, enhancer, other |
| [1_4_B](Notebooks/1_Aufgabe/1_4_CRE_Classification/1_4_B_Visualisation.ipynb) | Visualization of CRE classes | Distinct signal/variance patterns per class confirmed |
| [1_4_C](Notebooks/1_Aufgabe/1_4_CRE_Classification/1_4_C.ipynb) | CRE activity across lineages | Lineage-specific CRE clusters identified |
| [1_4_D](Notebooks/1_Aufgabe/1_4_CRE_Classification/Aufgabe_1_4_D_CRE_Validation_1.ipynb) | Validation via signal/variance | Enhancers confirmed as more variable than promoters in signal space |

> **Conclusion:** In 1.2., CREs were classified into promoters (≤2 kb from TSS) and enhancers (>2 kb) based on TSS distance. Here, Enhancers show higher cross-cell variance, consistent with their cell-type-specific regulatory role.

---

## Part 2 — Linking Chromatin Accessibility to Gene Expression

### 2.1 Consistency Between Modalities
| Notebook | Description | Result |
|----------|-------------|--------|
| [2_1_A](Notebooks/2_Aufgabe/2_1%20Consistency%20Between%20Modalities/Aufgabe%202_1_A.ipynb) | ATAC-seq vs RNA-seq clustering comparison | Dendrogram similarity quantified; both modalities recover similar lineage structure |

> **Conclusion:** Clustering of RNA-seq and ATAC-seq data independently produces similar cell type relationships, confirming consistency between chromatin accessibility and gene expression.

---

### 2.2 Gene Expression Patterns
| Notebook | Description | Result |
|----------|-------------|--------|
| [2_2_A](Notebooks/2_Aufgabe/2_2%20Gene%20expression%20profiles/Aufgabe%202_2_A.ipynb) | Gene clustering by expression profiles | 3 distinct gene expression clusters identified |
| [2_2_B](Notebooks/2_Aufgabe/2_2%20Gene%20expression%20profiles/Aufgabe%202_2_B.ipynb) | Lineage-specific gene sets | Top 50/100 ILC-specific genes identified by log fold-change |
| [2_2_C](Notebooks/2_Aufgabe/2_2%20Gene%20expression%20profiles/Aufgabe%202_2_C.ipynb) | ILC progenitor subclusters | Distinct transcriptional clusters align with differentiation stages |

> **Conclusion:** RNA-seq clustering reveals 3 distinct gene expression clusters. ILC-specific genes (selected by log fold-change vs. all other immune cell types) show highly differential expression patterns already detectable at the progenitor level.

---

### 2.3 CRE–Gene Association via Correlation
| Notebook | Description | Result |
|----------|-------------|--------|
| [2_3_A](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_A.ipynb) | Pearson correlation pipeline | Peak-gene pairs linked within 100 kb (r > 0.5, BH-corrected p < 0.05) |
| [2_3_B](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_B.ipynb) | CRE location relative to TSS | Association density highest proximal to TSS, decays with distance |
| [2_3_C](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_C.ipynb) | CREs per gene / promoter associations | All significantly correlated CREs are enhancers — no promoters |
| [2_3_D](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_D.ipynb) | Closest CRE per gene | Closest associated CRE identified per gene; CREs associated with single genes only |
| [2_3_E](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_E.ipynb) | ILC-specific gene CRE analysis | ILC-specific genes predominantly linked to enhancer elements |

> **Conclusion:** correlation-based CRE–gene association reveals that association density peaks proximal to the TSS and decays with distance. Strikingly, all significantly correlated CREs are enhancers — promoters show no significant pairwise correlation with gene expression across ILC subtypes, consistent with their constitutive activity. ILC-specific genes are preferentially associated with enhancer elements.

---

### 2.4 CRE–Gene Association via Regression
| Notebook | Description | Result |
|----------|-------------|--------|
| [2_4_A](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_A.ipynb) | Ridge regression pipeline | High training R² (mean 0.998) across genes |
| [2_4_B](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_B.ipynb) | ILC-only vs. all cell types | Regression coefficients differ between ILC-only and full model |
| [2_4_C](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_C.ipynb) | Lineage-specific CRE drivers | Key CREs identified for ILC-specific genes |
| [2_4_D](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_D.ipynb) | Regression vs. correlation comparison | Regression explains more training variance but overfits (AUC ~0.62) |
| [2_4_E](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_E.ipynb) | Activating vs. repressing CREs | CRE function inferred from regression coefficient sign |
| [2_4_F](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_F.ipynb) | Repressive CREs per gene | Genes regulated primarily by repressive CREs identified |
| [2_4_G](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_G.ipynb) | Repressing vs. activating CRE location | Spatial distribution of activating/repressing CREs relative to TSS |
| [2_4_H](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_H.ipynb) | Multi-gene CREs | CREs acting on multiple genes identified |
| [2_4_I](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_I.ipynb) | CRE clustering with directionality | CRE clusters incorporating activating/repressing information |

> **Conclusion:** While Ridge regression achieves high training R², ROC analysis revealed poor generalizability (AUC ~0.62), indicating overfitting. Correlation-based association was therefore used for downstream analyses as the more robust approach.

---

## Answering the Core Question

> *How do differences in CRE activity between related cell types influence cellular identity and lineage differentiation?*

**ILC lineage specificty is driven by the activity of enhancers and not by promoters** 
Enhancers show significantly higher chromatin accessibility variability across ILC subtypes compared to promoters, suggesting that enhancer activity, (rather than promoter
accessibility), drives lineage-specific CRE differences.

<img width="1800" height="1800" alt="image" src="https://github.com/user-attachments/assets/9b58c1af-d3a8-4f99-bc90-a764b2529944" />

** ILC-Specific genes are pre-dominantly regulated by enhancers** 
Among the 100 ILCspecific genes with the highest variability, 20 show significant CRE-gene associations via correlation analysis. The associated CREs are predominantly enhancers, consistent with enhancer-driven regulation of ILC-specific gene expression programs.

<img width="2100" height="1800" alt="image" src="https://github.com/user-attachments/assets/8629d772-a23b-4630-b1c0-884a26bd4730" />


---

## Repository Structure

```
topic04_team04/
├── Notebooks/
│   ├── 1_Aufgabe/
│   │   ├── 1_1_QC/
│   │   ├── 1_2_Signal Variability/
│   │   ├── 1_3_Cell_Type_Clustering/
│   │   └── 1_4_CRE_Classification/
│   ├── 2_Aufgabe/
│   │   ├── 2_1 Consistency Between Modalities/
│   │   ├── 2_2 Gene expression profiles/
│   │   ├── 2_3 CRE–Gene Association via Correlation/
│   │   └── 2_4 CRE–Gene Association via Regression/
│   └── Proposal Frage/
│       └── Antwort.ipynb          ← Synthesis notebook
├── config.py                      ← Path configuration
└── README.md
```

---

## Setup

```bash
# Install dependencies
uv sync

# Activate environment
source .venv/bin/activate
```

All paths are configured via `config.py` at the repo root. Notebooks in subdirectories require:
```python
sys.path.append(str(Path().resolve().parent.parent.parent))
from config import RAW, PRCD
```
