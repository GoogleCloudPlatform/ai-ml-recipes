# AI/ML Recipes for Gemini Enterprise, Managed Service for Apache Spark, and BigQuery

AI/ML Recipes for Gemini Enterprise, Managed Service for Apache Spark, and BigQuery is an open-source repository to jumpstart data processing, machine learning, and generative AI notebooks using **Gemini Enterprise** (formerly Vertex AI), **BigQuery**, and **[Managed Service for Apache Spark](https://cloud.google.com/products/managed-service-for-apache-spark)** (serverless, formerly Dataproc Serverless).

We provide a collection of hands-on AI/ML notebooks for you to adapt, extend, and run on your own data.
You can clone this repository and execute PySpark notebooks on Managed Service for Apache Spark (serverless Runtime 4.0 via `google-cloud-spark-connect`), and run [BigQuery DataFrames](https://cloud.google.com/python/docs/reference/bigframes/latest) (`bigframes`) and BigQuery AI SQL notebooks from any Python environment.

[![Open in Cloud Shell](https://gstatic.com/cloudssh/images/open-btn.svg)](https://shell.cloud.google.com/?cloudshell_git_repo=https://github.com/GoogleCloudPlatform/ai-ml-recipes.git)

## Notebooks
Please refer to each notebook folder's documentation for more information:

| Title | Industry | Topic | Sub Topic | Main Technologies |
|-------|----------|-------|-----------|----------------|
| [Fine-tuning Gemini for Domain Specificity](./notebooks/generative_ai/finetuning/translation_finetuning.ipynb) | Media & Entertainment | Generative AI | Fine tuning | PySpark, Iceberg, Gemini |
| [Generate description from videos using PySpark and Gemini](./notebooks/generative_ai/content_generation/description_from_video.ipynb) | Retail | Generative AI | Content Generation | PySpark, GCS, Gemini |
| [Processing images with generative AI](./notebooks/generative_ai/content_generation/product_attributes_from_image.ipynb) | Retail | Generative AI | Content Generation | PySpark, GCS, Gemini |
| [Customer Price Index forecast using PySpark and Monte Carlo](./notebooks/sampling/monte_carlo/customer_price_index.ipynb) | Financial | Sampling | Monte Carlo method | PySpark, Iceberg, NumPy |
| [Multimodal content enrichment](./notebooks/generative_ai/content_generation/banner_advertising_understanding.ipynb) | Retail | Generative AI | Content Generation | BigFrames, GCS, Gemini, BigQuery |
| [Text Classification using Gemini Supervised Fine-Tuning (SFT)](./notebooks/generative_ai/classification/toxicity_classification.ipynb) | Media & Entertainment | Generative AI | Classification | BigFrames, Gemini, Gemini Enterprise |
| [Unstructured document analysis with AI](./notebooks/generative_ai/summarization/automated_contract_risk_and_compliance_review.ipynb) | Financial | Generative AI | Summarization | BigQuery, SQL, Gemini |
| [Asset Price Forecast using Iceberg and Prophet](./notebooks/forecast/asset_price_forecast.ipynb) | Finance | Forecast | Prophet | PySpark, Managed Service for Apache Spark, Apache Iceberg, Prophet, BigQuery, GCS |
| [Propensity Modeling & Churn Predictions](./notebooks/analytics/purchase_predictions_spark.ipynb) | Retail | Analytics | Purchase Predictions | PySpark, Spark ML, BigQuery, Managed Service for Apache Spark, GCS |
| [Time Series Forecast](./notebooks/forecast/arima_timesfm_bigquery.ipynb) | Retail | Forecast | ARIMA and TimesFM | BigQuery, BigQuery ML, ARIMA, TimesFM, Python, Matplotlib |
| [Time Series Forecast (Antigravity)](./notebooks/forecast/arima_timesfm_bigquery_ag.ipynb) | Retail | Forecast | ARIMA and TimesFM | BigQuery, BigQuery ML, ARIMA, TimesFM, Python, Matplotlib |
| [Data Engineering with GeoSpacial data](./notebooks/analytics/assessing_risks_geospatial_bqml.ipynb) | Agriculture | Analytics | Geospatial | BigQuery, Google Earth Engine, BigFrames, GeoPandas, BigQuery ML |
| [Product Data Analysis using BigQuery](./notebooks/analytics/investigating_poor_product_sales.ipynb) | Retail | Analytics | Performance Analysis | BigQuery, Gemini Enterprise, XGBoost, Pandas |
| [Vector Search and embeddings](./notebooks/analytics/image_based_home_search.ipynb) | Retail | Analytics | Image Search | BigQuery, BigQuery ML, ObjectRef, Gemini, GCS, SQL, Python |
| [Customer Segmentation](./notebooks/analytics/identifying_customer_segments.ipynb) | Retail | Analytics | Identifying Customer Segments | BigQuery, BigQuery ML, Gemini, Generative AI, SQL, K-Means Clustering |
| [Movie reviews sentiment analysis using PySpark and Gemini](./notebooks/generative_ai/sentiment_analysis/sentiment_analysis_movie_reviews.ipynb) | Media & Entertainment | Generative AI | Sentiment Analysis | PySpark, Spark Connect, Gemini, BigQuery |
| [Price Prediction using Decision Tree Regression (PySpark MLlib)](./notebooks/regression/decision_tree_regression/housing_prices_prediction.ipynb) | Mobility | Regression | Decision Tree Regression | PySpark, Managed Service for Apache Spark, Spark ML, Iceberg |
| [Beverage Category Classification (Multinomial Logistic Regression)](./notebooks/classification/logistic_regression/wine_quality_classification_mlr.ipynb) | Retail | Classification | Logistic Regression | PySpark, Managed Service for Apache Spark, Spark ML, Iceberg |
| [Predict penguin weight using Linear Regression and Bigframes](./notebooks/regression/linear_regression/penguim_weight_prediction.ipynb) | Environmental | Regression | Linear Regression | BigFrames, BigQuery |
| [Imbalanced Binary Classification with Linear SVM (PySpark MLlib)](./notebooks/classification/linear_support_vector_machine/predictive_maintenance.ipynb) | Finance | Classification | Linear Support Vector Machine | PySpark, Managed Service for Apache Spark, Spark ML, Iceberg |
| [Text Classification with Multilayer Perceptron Classifier (PySpark MLlib)](./notebooks/classification/multilayer_perceptron_classifier/sms_spam_filtering.ipynb) | Technology | Classification | Multilayer Perceptron Classifier | PySpark, Managed Service for Apache Spark, Spark ML, Iceberg |
| [Bike Trip Duration Prediction using PySpark and BigQuery](./notebooks/regression/random_forest_regression/bike_trip_duration_prediction.ipynb) | Mobility | Regression | Random Forest Regression | PySpark, Managed Service for Apache Spark, Spark ML, BigQuery |
| [PDF summarization using Gemini and PySpark](./notebooks/generative_ai/summarization/pdf_contracts_summarization.ipynb) | Financial | Generative AI | Summarization | PySpark, Managed Service for Apache Spark, Gemini, BigQuery |
| [Accelerated Data Analytics with Google Cloud and NVIDIA](./notebooks/analytics/gpu_accelerated_analytics.ipynb) | IT Services | Analytics | GPU Accelerated Analytics | pandas, cuDF, NVIDIA GPUs, Google Cloud, Colab Enterprise, Google Cloud Storage, pyarrow, Matplotlib, NumPy |
| [Accelerated Data Science with Google Cloud and NVIDIA](./notebooks/regression/gpu_accelerated_regression/gpu_accelerated_regression.ipynb) | Mobility | Regression | GPU Accelerated Regression | NVIDIA CUDA-X, cuDF, cuML, XGBoost, pandas, scikit-learn, Google Cloud, Colab Enterprise, Google Cloud Storage |
| [Data Science with PySpark and Distributed XGBoost](./notebooks/regression/distributed_pyspark_xgboost/distributed_pyspark_xgboost.ipynb) | Mobility | Regression | Distributed Pyspark Xgboost | PySpark, Managed Service for Apache Spark, XGBoost, Spark MLlib, Spark SQL, Iceberg, Pandas |
| [Product Data Analysis using PySpark and Gemini](./notebooks/analytics/investigating_poor_product_sales_pyspark.ipynb) | Retail | Analytics | Performance Analysis | PySpark, Gemini, XGBoost, Gemini Enterprise, Spark ML, GCS, Matplotlib, Pandas |


Google Cloud products quickstarts:

| Title | Topic | Sub Topic | Main Technologies |
|-------|-------|-----------|----------------|
| [Delta format in GCS Quickstart](./notebooks/quickstart/delta_format/delta_quickstart.ipynb) | Quickstart | Delta | PySpark, Managed Service for Apache Spark, GCS, Delta |
| [Borderless Lakehouse Iceberg REST Catalog Quickstart](./notebooks/quickstart/dataproc_metastore/metastore_spark_quickstart.ipynb) | Quickstart | Borderless Lakehouse | PySpark, Managed Service for Apache Spark, Apache Iceberg |
| [Dataproc cluster insights with BigQuery](./notebooks/analytics/dataproc_cluster_insights_bigquery.ipynb) | Quickstart | Dataproc | BigQuery, Dataproc |
| [Bigframes Quickstart](./notebooks/quickstart/bigframes/bigframes_quickstart.ipynb) | Quickstart | Bigframes | BigFrames, BigQuery, Gemini |
| [Apache Iceberg on BQ Quickstart](./notebooks/quickstart/iceberg/iceberg_quickstart.ipynb) | Quickstart | Iceberg | BigQuery, Apache Iceberg |
| [Agent2Agent Quickstart](./notebooks/quickstart/agent2agent/a2a_quickstart.ipynb) | Quickstart | Agent2Agent | Gemini, Google ADK, A2A, Gemini Enterprise |
| [Google ADK Session management with Cloud SQL](./notebooks/quickstart/google_adk/adk_session_with_cloudsql.ipynb) | Quickstart | Google ADK | Gemini, Google ADK, Cloud SQL, SQLite |

### Spark Hub Code Samples

Interactive notebooks, Spark SQL demos, and dbt pipelines powering the Managed Service for Apache Spark overview page in the Google Cloud console (see [notebooks/spark-hub-code-samples/README.md](./notebooks/spark-hub-code-samples/README.md) for the full catalog):

| Title | Folder / Path | Description |
|-------|---------------|-------------|
| [Getting started: interactive Serverless Spark notebook](./notebooks/spark-hub-code-samples/new-notebook/demo.ipynb) | `new-notebook/` | Starter notebook using `ManagedSparkSession` on Managed Service for Apache Spark |
| [Exploratory Analysis](./notebooks/spark-hub-code-samples/04-exploratory-analysis/demo.ipynb) | `04-exploratory-analysis/` | Interactive exploratory data analysis on Serverless Spark |
| [Fraud Detection](./notebooks/spark-hub-code-samples/201-fraud-detection/demo.ipynb) | `201-fraud-detection/` | Fraud detection ML workflow on Managed Service for Apache Spark |
| [PCB Defect Detection](./notebooks/spark-hub-code-samples/202-pcb-defect-detection/demo.ipynb) | `202-pcb-defect-detection/` | Visual PCB defect detection demo on Managed Service for Apache Spark |
| [Production-grade dbt Pipelines](./notebooks/spark-hub-code-samples/51-dbt-pipelines/) | `51-dbt-pipelines/` | Bronze/Silver/Gold medallion dbt models on Managed Service for Apache Spark |

## Public Datasets
The notebooks read public data from Google Cloud's **Borderless Lakehouse Public Datasets** (`lakehouse-public-data` and `biglake-public-nyc-taxi-iceberg`), **BigQuery Public Datasets** (`bigquery-public-data`), and Google-maintained multimodal samples in **[gs://cloud-samples-data](https://console.cloud.google.com/storage/browser/cloud-samples-data)**.

See the [Public Datasets guide](./public_datasets/public_datasets.ipynb) for the catalog overview, available namespaces and sample media paths, and working `ManagedSparkSession` (`google-cloud-spark-connect`), BigQuery, and BigFrames examples. For full Borderless Lakehouse catalog documentation, visit the [Borderless Lakehouse public datasets guide](https://docs.cloud.google.com/lakehouse/docs/public-datasets).

### Antigravity <img src="docs/images/google_data_cloud/antigravity-color.svg" height="24" style="vertical-align: middle;"/> Data Cloud extension

These notebooks (Spark and BigQuery) are available from your Antigravity when using the [Google Cloud Data Cloud Extension](https://docs.cloud.google.com/data-cloud-extension/antigravity/install):

<img src="docs/images/google_data_cloud/data-cloud-extension.png" alt="drawing" width="1400"/>

### Cloud Code VSCode extension

These notebooks are available from your VSCode IDE when using the [Cloud Code extension](https://cloud.google.com/code/docs/vscode). You can go to **Notebook Templates** and download each template to your environment:

<img src="docs/images/vscode-cloud-code.png" alt="drawing" width="1400"/>

### Usage in Gemini Enterprise Workbench notebooks

These notebooks are available from within the **Gemini Enterprise Workbench** (formerly Vertex AI Workbench) notebooks environment.
Navigate to the JupyterLab home screen and click on **Notebooks** to browse the templates and copy them into your environment.

<img src="docs/images/vertex-notebook-templates.png" alt="drawing" width="600"/>
<br>
<img src="docs/images/vertex-notebook-templates-list.png" alt="drawing" width="1400"/>

## Usage in your local environment

1) Install the [Google Cloud CLI (`gcloud`)](https://cloud.google.com/sdk/docs/install)
2) Run `gcloud init` and `gcloud auth application-default login` to set up your default Google Cloud configuration
3) Clone this repository:
   ```bash
   git clone https://github.com/GoogleCloudPlatform/ai-ml-recipes.git
   ```
4) Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
5) For the **PySpark notebooks**, connect directly to **[Managed Service for Apache Spark](https://cloud.google.com/products/managed-service-for-apache-spark)** (serverless) using `google-cloud-spark-connect` (`ManagedSparkSession`, Runtime `4.0`):
    - 5.1) [*Managed Service for Apache Spark (Serverless)*] Use `ManagedSparkSession.builder` directly (with your `PROJECT_ID`, `REGION`, and `SUBNET`) or create a [Session Template / Runtime Profile](https://cloud.google.com/dataproc-serverless/docs/guides/create-serverless-sessions-templates). Ensure your VPC subnet has Private Google Access enabled ([network configuration](https://cloud.google.com/dataproc-serverless/docs/concepts/network)).
    - 5.2) [*Local runtime*] Use your local PySpark runtime for quick local experiments.
6) For the **BigFrames and BigQuery AI SQL notebooks**, no Spark session is required; run from any Python environment and processing runs serverless in BigQuery in your Google Cloud project.

#### BigQuery Jupyter Plugin

We also recommend the [BigQuery Jupyter Plugin](https://github.com/GoogleCloudDataproc/dataproc-jupyter-plugin), installed automatically with `pip install -r requirements.txt`, which lets you:

- Connect JupyterLab notebooks to Managed Service for Apache Spark and Dataproc clusters
- Develop in Python, SQL, Java/Scala, and R
- Manage serverless sessions, clusters, and batch workloads
- Deploy notebooks as recurring jobs and inspect Cloud/Spark logs inside JupyterLab
- Browse BigQuery datasets/schemas and Google Cloud Storage (GCS) buckets

## Contributing
See the contributing [instructions](./CONTRIBUTING.md) to get started contributing.

## License
All solutions within this repository are provided under the [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) license. Please see the [LICENSE](/LICENSE) file for more detailed terms and conditions.

## Disclaimer
This repository and its contents are not an official Google Product.

## Contact
Questions, issues, and comments can be raised via GitHub issues.
