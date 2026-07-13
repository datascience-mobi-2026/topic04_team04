# How do differences in CRE activity between related cell types influence cellular identity and lineage differentiation?

**Team:** Sina Berthold, Ronja Hornschuh, Ansgar Jahn & Jannik Maurus  
**Supervisor:** Dr. Alexander Sasse  
**Tutor:** Simon Westermann

---

## Abstract

Using paired ATAC-seq and RNA-seq data from the ImmGen consortium, we demonstrate that enhancers exhibit significantly greater chromatin accessibility variability across ILC subtypes than promoters. Correlation-based CRE–gene mapping reliably links ATAC-seq peaks to gene expression, and reveals that ILC-specific genes are predominantly associated with enhancer elements rather than promoters. Together, these findings support a model in which differential enhancer activity, rather than promoter usage, underlies ILC lineage-specific gene expression programs.

---

## Setup

<details>
<summary><b>Click to expand: Installation & Configuration</b></summary>

```bash
# Install dependencies
uv sync

# Activate environment
source .venv/bin/activate
```

All paths are configured via `config.py` at the repo root. Notebooks in subdirectories require:

```python
sys.path.append(str(Path().resolve().parent.parent.parent))
from config import RAW, PRCD, PLOTS
```

### Repository Structure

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
│   └── Conclusion/
│       └── Proposal question.ipynb
├── config.py
└── README.md
```

</details>

---

## Part 1 - Chromatin Landscape

### 1.1 Quality Control

<details>
<summary><b>Notebooks</b></summary>

| Notebook | Description |
|----------|-------------|
| [1_1_A](Notebooks/1_Aufgabe/1_1_QC/Aufgabe_1_1_A.ipynb) | OCR signal distribution across cell types |
| [1_1_B](Notebooks/1_Aufgabe/1_1_QC/Aufgabe_1_1_B.ipynb) | Signal vs. sequencing depth / QC metrics |
| [1_1_C](Notebooks/1_Aufgabe/1_1_QC/Aufgabe_1_1_C.ipynb) | Cell type exclusion criteria |
| [1_1_D](Notebooks/1_Aufgabe/1_1_QC/Aufgabe_1_1_D.ipynb) | Normalization assessment |

</details>

<details>
<summary><b>Result & Conclusion</b></summary>

Re-analysis confirmed the high data quality reported by Yoshida et al. therefore consistent signal distributions across cell types with no systematic biases requiring additional normalization. 
</details>

---

### 1.2 Signal Variability Across CREs

<details>
<summary><b>Notebooks</b></summary>

| Notebook | Description |
|----------|-------------|
| [1_2_A](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe_1_2_A.ipynb) | Peak filtering by signal (two-sided T-test) |
| [1_2_B](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe_1_2_B.ipynb) | Promoter vs. enhancer accessibility signature |
| [1_2_B all cells](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe1_2_B_all_cells.ipynb) | Signal variability across all cell types |
| [1_2_C](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe_1_2_C.ipynb) | Accessibility vs. TSS distance |
| [1_2_D](Notebooks/1_Aufgabe/1_2_Signal%20Variability/Aufgabe_1_2_D.ipynb) | Intronic vs. intergenic enhancers |

</details>

<details>
<summary><b>Result & Conclusion</b></summary>

Enhancers exhibit significantly higher cross-cell-type variability than promoters, suggesting that enhancer activity (not promoter accessibility) drives lineage-specific chromatin differences.

</details>

---

### 1.3 Cell Type Clustering

<details>
<summary><b>Notebooks</b></summary>

| Notebook | Description |
|----------|-------------|
| [Data Cleanup / PCA](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/Datacleanup_PCA.ipynb) | Data preprocessing and full PCA (38 PCs → ~75% variance) |
| [1_3_A](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/1_3_A_ATAC-seq_Clustering.ipynb) | PCA + K-Means clustering |
| [1_3_B](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/1_3_B_Lineage_reconstruction.ipynb) | Hierarchical clustering / dendrogram (Ward linkage) |
| [1_3_C](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/1_3_C_PCA_Optmisation.ipynb) | PCA optimisation & similarity metrics |
| [1_3_extra](Notebooks/1_Aufgabe/1_3_Cell_Type_Clustering/1_3_extra.ipynb) | Clustering restricted to CREs only |

</details>

<details>
<summary><b>Result & Conclusion</b></summary>

PCA of ATAC-seq signal across all immune cell types reveals clear separation of major lineages. Hierarchical clustering partly recapitulates the known ILC lineage tree from Yoshida et al. Restricting to top-variance peaks further improves lineage separation, confirming that cell-type-specific chromatin accessibility is concentrated in a subset of highly variable CREs.

</details>

---

### 1.4 CRE Classification

<details>
<summary><b>Notebooks</b></summary>

| Notebook | Description |
|----------|-------------|
| [1_4_A](Notebooks/1_Aufgabe/1_4_CRE_Classification/1_4_A_Classes%20new.ipynb) | CRE classification by TSS distance |
| [1_4_B](Notebooks/1_Aufgabe/1_4_CRE_Classification/1_4_B_Visualisation.ipynb) | Visualization of CRE classes |
| [1_4_C](Notebooks/1_Aufgabe/1_4_CRE_Classification/1_4_C.ipynb) | CRE activity across lineages |
| [1_4_D](Notebooks/1_Aufgabe/1_4_CRE_Classification/Aufgabe_1_4_D_CRE_Validation_1.ipynb) | Validation via signal/variance |

</details>

<details>
<summary><b>Result & Conclusion</b></summary>

CREs were already classified into promoters (≤2 kb from TSS) and enhancers (2-100 kb from TSS + correlation with RNA-seq) primarily based on TSS distance (see 1_2_B). Here we show that Enhancers show higher cross-cell variance, consistent with their cell-type-specific regulatory role. We could not reproduce 1_2_B's categories using only ATACseq-data, indicating the intricate interplay between several biological processes of gene expression.

</details>

---

## Part 2 - Linking Chromatin Accessibility to Gene Expression

### 2.1 Consistency Between Modalities

<details>
<summary><b>Notebooks</b></summary>

| Notebook | Description |
|----------|-------------|
| [2_1_A](Notebooks/2_Aufgabe/2_1%20Consistency%20Between%20Modalities/Aufgabe%202_1_A.ipynb) | ATAC-seq vs RNA-seq clustering comparison |

</details>

<details>
<summary><b>Result & Conclusion</b></summary>

Clustering of RNA-seq and ATAC-seq data independently produces similar cell type relationships, confirming consistency between chromatin accessibility and gene expression.

</details>

---

### 2.2 Gene Expression Patterns

<details>
<summary><b>Notebooks</b></summary>

| Notebook | Description |
|----------|-------------|
| [2_2_A](Notebooks/2_Aufgabe/2_2%20Gene%20expression%20profiles/Aufgabe%202_2_A.ipynb) | Gene clustering by expression profiles |
| [2_2_B](Notebooks/2_Aufgabe/2_2%20Gene%20expression%20profiles/Aufgabe%202_2_B.ipynb) | Lineage-specific gene sets (top 50/100 by log fold-change) |
| [2_2_C](Notebooks/2_Aufgabe/2_2%20Gene%20expression%20profiles/Aufgabe%202_2_C.ipynb) | ILC progenitor subclusters |

</details>

<details>
<summary><b>Result & Conclusion</b></summary>

RNA-seq clustering reveals three distinct gene expression clusters. ILC-specific genes show highly differential expression patterns already detectable at the progenitor level, suggesting that lineage-specific transcriptional clusters are established in differentiation.

</details>

---

### 2.3 CRE-Gene Association via Correlation

<details>
<summary><b>Notebooks</b></summary>

| Notebook | Description |
|----------|-------------|
| [2_3_A](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_A.ipynb) | Pearson correlation pipeline (r > 0.5, BH-corrected p < 0.05) |
| [2_3_B](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_B.ipynb) | CRE location relative to TSS |
| [2_3_C](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_C.ipynb) | CREs per gene / promoter associations |
| [2_3_D](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_D.ipynb) | Closest CRE per gene |
| [2_3_E](Notebooks/2_Aufgabe/2_3%20CRE%E2%80%93Gene%20Association%20via%20Correlation/Aufgabe%202_3_E.ipynb) | ILC-specific gene CRE analysis |

</details>

<details>
<summary><b>Result & Conclusion</b></summary>

Correlation-based CRE–gene mapping reveals that association density peaks proximal to the TSS and decays with distance. Strikingly, all significantly correlated CREs are enhancers — promoters show no significant pairwise correlation with gene expression across ILC subtypes, consistent with their constitutive activity. ILC-specific genes are preferentially associated with enhancer elements.

</details>

---

### 2.4 CRE-Gene Association via Regression

<details>
<summary><b>Notebooks</b></summary>

| Notebook | Description |
|----------|-------------|
| [2_4_A](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_A.ipynb) | Ridge regression pipeline |
| [2_4_B](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_B.ipynb) | ILC-only vs. all cell types |
| [2_4_C](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_C.ipynb) | Lineage-specific CRE drivers |
| [2_4_D](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_D.ipynb) | Regression vs. correlation comparison + ROC analysis |
| [2_4_E](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_E.ipynb) | Activating vs. repressing CREs |
| [2_4_F](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_F.ipynb) | Repressive CREs per gene |
| [2_4_G](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_G.ipynb) | Spatial distribution of activating/repressing CREs |
| [2_4_H](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_H.ipynb) | CREs acting on multiple genes |
| [2_4_I](Notebooks/2_Aufgabe/2_4%20CRE%E2%80%93Gene%20Association%20via%20Regression/Aufgabe%202_4_I.ipynb) | CRE clustering with directionality |

</details>

<details>
<summary><b>Result & Conclusion</b></summary>

While regression achieves high training R², ROC analysis revealed poor generalizability (AUC ~0.62), indicating overfitting. Correlation-based association was therefore used for all downstream analyses as the more robust approach.

</details>

---

## Answering the Core Question

> *How do differences in CRE activity between related cell types influence cellular identity and lineage differentiation?*

**ILC lineage specificity is driven by enhancer activity, not promoter usage.**
<img src="plots/chromatin_access_variability_enhancer_vs_promoter.png" width="500">

Enhancers show significantly higher chromatin accessibility variability across ILC subtypes compared to promoters, suggesting that differential enhancer activity drives lineage-specific CRE differences.
<img src="plots/CRE_category_per_ILC_specific_gene_new.png" width="500">

Among the 100 ILC-specific genes with the highest variability, 20 show significant CRE-gene associations via correlation analysis. The associated CREs are predominantly enhancers, consistent with enhancer-driven regulation of ILC-specific gene expression.

→ [See Conclusions](Notebooks/Conclusion/Proposal%20questions.ipynb)
