# AI/ML Recipes for Vertex AI, Serverless Spark and BigQuery

AI/ML Recipes for Vertex AI, Serverless Spark and BigQuery open-source project is an effort to jumpstart your development of data processing and machine learning notebooks using VertexAI, BigQuery and Dataproc's distributed processing capabilities.

We are release a set of machine learning focused notebooks, for you to adapt, extend, and use to solve your use cases using your own data.  
You can easily clone the repo and start executing the notebooks right way using your Dataproc cluster or Dataproc Serverless Runtime for the PySpark notebooks, and any environment for the [BigQuery Dataframes](https://cloud.google.com/python/docs/reference/bigframes/latest) (Bigframes) notebooks.

[![Open in Cloud Shell](https://gstatic.com/cloudssh/images/open-btn.svg)](https://shell.cloud.google.com/?cloudshell_git_repo=https://github.com/GoogleCloudPlatform/ai-ml-recipes.git)

## Notebooks
Please refer to each notebooks folder documentation for more information:

| Title | Industry | Topic | Sub Topic | Main Technologies |
|-------|----------|-------|-----------|----------------|
| [Fine-tuning Gemini for Domain Specificity](./notebooks/generative_ai/finetuning/translation_finetuning.ipynb) | Media & Entertainment | Generative AI | Fine tuning | PySpark, Iceberg. Gemini |
| [Generate description from videos using PySpark and Gemini](./notebooks/generative_ai/content_generation/description_from_video.ipynb) | Retail | Generative AI | Content Generation | PySpark, GCS, Gemini |
| [Processing images with generative AI](./notebooks/generative_ai/content_generation/product_attributes_from_image.ipynb) | Retail | Generative AI | Content Generation | PySpark, GCS, Gemini |
| [Customer Price Index forecast using PySpark and Monte Carlo](./notebooks/sampling/monte_carlo/customer_price_index.ipynb) | Financial | Sampling | Monte Carlo method | PySpark, GCS, NumPy |
| [Multimodal content enrichment](./notebooks/generative_ai/content_generation/banner_advertising_understanding.ipynb) | Retail | Generative AI | Content Generation | BigFrames, GCS, Gemini, BigQuery |
| [Toxicity classification using Gemini fine-tuned](./notebooks/generative_ai/classification/toxicity_classification.ipynb) | Gaming | Generative AI | Classification | BigFrames, Gemini, Vertex AI |
| [Unstructured document analysis with AI](./notebooks/generative_ai/summarization/automated_contract_risk_and_compliance_review.ipynb) | Financial | Generative AI | Summarization | BigQuery, SQL, Gemini |
| [Asset Price Forecast using Iceberg and Prophet](./notebooks/forecast/asset_price_forecast.ipynb) | Finance | Forecast | Prophet | PySpark, Dataproc Serverless, Apache Iceberg, Prophet, BigQuery, GCS |
| [Propensity Modeling & Churn Predictions](./notebooks/analytics/purchase_predictions_spark.ipynb) | Retail | Analytics | Purchase Predictions | PySpark, Spark ML, BigQuery, Dataproc, GCS |
| [Time Series Forecast](./notebooks/forecast/arima_timesfm_bigquery.ipynb) | Retail | Forecast | ARIMA and TimesFM | BigQuery, BigQuery ML, ARIMA, TimesFM, Python, Matplotlib |
| [Time Series Forecast (Antigravity)](./notebooks/forecast/arima_timesfm_bigquery_ag.ipynb) | Retail | Forecast | ARIMA and TimesFM | BigQuery, BigQuery ML, ARIMA, TimesFM, Python, Matplotlib |
| [Data Engineering with GeoSpacial data](./notebooks/analytics/assessing_risks_geospatial_bqml.ipynb) | Agriculture | Analytics | Geospatial | BigQuery, Google Earth Engine, BigFrames, GeoPandas, BigQuery ML |
| [Product Data Analysis using BigQuery](./notebooks/analytics/investigating_poor_product_sales.ipynb) | Retail | Analytics | Performance Analysis | BigQuery, Vertex AI, XGBoost, Pandas |
| [Vector Search and embeddings](./notebooks/analytics/image_based_home_search.ipynb) | Real Estate | Analytics | Image Search | BigQuery, BigQuery ML, Gemini, GCS, SQL, Python |
| [Customer Segmentation](./notebooks/analytics/identifying_customer_segments.ipynb) | Retail | Analytics | Identifying Customer Segments | BigQuery, BigQuery ML, Gemini, Generative AI, SQL, K-Means Clustering |
| [Movie reviews sentiment analysis using PySpark and Gemini](./notebooks/generative_ai/sentiment_analysis/sentiment_analysis_movie_reviews.ipynb) | Media & Entertainment | Generative AI | Sentiment Analysis | PySpark, Spark Connect, Gemini, BigQuery |
| [Housing prices prediction](./notebooks/regression/decision_tree_regression/housing_prices_prediction.ipynb) | Financial | Regression | Decision Tree Regression | PySpark, Spark ML, GCS |
| [Wine quality classification using Logistic Regression and PySpark](./notebooks/classification/logistic_regression/wine_quality_classification_mlr.ipynb) | Retail | Classification | Logistic Regression | PySpark, Spark ML, GCS |
| [Predict penguim weight using Linear Regression and Bigframes](./notebooks/regression/linear_regression/penguim_weight_prediction.ipynb) | Environmental | Regression | Linear Regression | BigFrames, BigQuery |
| [Predictive Maintenance for machines](./notebooks/classification/linear_support_vector_machine/predictive_maintenance.ipynb) | Manufacturing | Classification | Linear Support Vector Machine | PySpark, Spark ML, GCS |
| [SMS Spam Filtering using PySpark and Spark ML](./notebooks/classification/multilayer_perceptron_classifier/sms_spam_filtering.ipynb) | Telecom | Classification | Multilayer Perceptron Classifier | PySpark, Spark ML, GCS |
| [Bike Trip Duration Prediction using PySpark and BigQuery](./notebooks/regression/random_forest_regression/bike_trip_duration_prediction.ipynb) | Mobility | Regression | Random Forest Regression | PySpark, Spark ML, BigQuery |
| [PDF summarization using Gemini and PySpark](./notebooks/generative_ai/summarization/pdf_contracts_summarization.ipynb) | Financial | Generative AI | Summarization | PySpark, SparkML, Gemini, BigQuery |
| [Accelerated Data Analytics with Google Cloud and NVIDIA](./notebooks/analytics/gpu_accelerated_analytics.ipynb) | IT Services | Analytics | GPU Accelerated Analytics | pandas, cuDF, NVIDIA GPUs, Google Cloud, Colab Enterprise, Google Cloud Storage, pyarrow, Matplotlib, NumPy |
| [Accelerated Data Science with Google Cloud and NVIDIA](./notebooks/regression/gpu_accelerated_regression/gpu_accelerated_regression.ipynb) | Mobility | Regression | GPU Accelerated Regression | NVIDIA CUDA-X, cuDF, cuML, XGBoost, pandas, scikit-learn, Google Cloud, Colab Enterprise, Google Cloud Storage |
| [Data Science with PySpark and Distributed XGBoost](./notebooks/regression/distributed_pyspark_xgboost/distributed_pyspark_xgboost.ipynb) | Mobility | Regression | Distributed Pyspark Xgboost | PySpark, Apache Spark, XGBoost, Spark MLlib, Spark SQL, GCS, Pandas |
| [Product Data Analysis using PySpark and Gemini](./notebooks/analytics/investigating_poor_product_sales_pyspark.ipynb) | Retail | Analytics | Performance Analysis | PySpark, Gemini, XGBoost, Vertex AI, Spark ML, GCS, Matplotlib, Pandas |


Google Cloud products quickstarts:

| Title | Topic | Sub Topic | Main Technologies |
|-------|-------|-----------|----------------|
| [Delta format in GCS Quickstart](./notebooks/quickstart/delta_format/delta_quickstart.ipynb) | Quickstart | Delta | PySpark, GCS, Delta |
| [Dataproc Metastore](./notebooks/quickstart/dataproc_metastore/metastore_spark_quickstart.ipynb) | Quickstart | Dataproc Metastore | PySpark, Dataproc Metastore |
| [Dataproc cluster insights with BigQuery](./notebooks/analytics/dataproc_cluster_insights_bigquery.ipynb) | Quickstart | Dataproc | BigQuery, Dataproc |
| [Bigframes Quickstart](./notebooks/quickstart/bigframes/bigframes_quickstart.ipynb) |  Quickstart | Bigframes | BigFrames, BigQuery, Gemini |
| [Apache Iceberg on BQ Quickstart](./notebooks/quickstart/iceberg/iceberg_quickstart.ipynb) | Quickstart | Iceberg | BigQuery, Apache Iceberg |
| [Agent2Agent Quickstart](./notebooks/quickstart/agent2agent/a2a_quickstart.ipynb) | Quickstart | Agent2Agent | Gemini, Google ADK, A2A, Vertex AI |
| [Google ADK Session management with Cloud SQL](./notebooks/quickstart/google_adk/adk_session_with_cloudsql.ipynb) | Quickstart | Google ADK | Gemini, Google ADK, Cloud SQL, SQLite |
| [Getting started: interactive Serverless Spark notebook](./notebooks/spark-hub-code-samples/new-notebook/demo.ipynb) | Quickstart | Spark Hub Code Samples | PySpark, Spark Connect, Managed Service for Apache Spark (Serverless) |

## Public Datasets
The notebooks read public data from Google Cloud's **Borderless Lakehouse Public Datasets** (`lakehouse-public-data` and `biglake-public-nyc-taxi-iceberg`), **BigQuery Public Datasets** (`bigquery-public-data`), and Google-maintained multimodal samples in **[gs://cloud-samples-data](https://console.cloud.google.com/storage/browser/cloud-samples-data)**.

See the [Public Datasets guide](./public_datasets/public_datasets.ipynb) for the catalog overview, available namespaces and sample media paths, and working `DataprocSparkSession`, BigQuery, and BigFrames examples. For full Borderless Lakehouse catalog documentation, visit the [Borderless Lakehouse public datasets guide](https://docs.cloud.google.com/lakehouse/docs/public-datasets).

### Antigravity <img src="docs/images/google_data_cloud/antigravity-color.svg" height="24" style="vertical-align: middle;"/> Data Cloud extension

These notebooks (Spark and BigQuery) are available from your Antigravity when using the [Google Cloud Data Cloud Extension](https://docs.cloud.google.com/data-cloud-extension/antigravity/install):

<img src="docs/images/google_data_cloud/data-cloud-extension.png" alt="drawing" width="1400"/>

### Cloud Code VSCode extension

These notebooks are available from your VSCode IDE when using the [Cloud Code extension](https://cloud.google.com/code/docs/vscode). You can go to **Notebook Templates** and download each template to your environment:

<img src="docs/images/vscode-cloud-code.png" alt="drawing" width="1400"/>

### Usage in Vertex AI Workbench notebooks

These notebooks are available from within the Vertex AI Workbench notebooks environment.  
Navigate to JupyterLab home screen and click on Notebooks to see the list of notebooks and a button for you to download/copy them into your environment.

<img src="docs/images/vertex-notebook-templates.png" alt="drawing" width="600"/>
<br>
<img src="docs/images/vertex-notebook-templates-list.png" alt="drawing" width="1400"/>

## Usage in your local environment

1) Install [gcloud cli](https://cloud.google.com/sdk/docs/install)
2) Run `gcloud init` to setup your default GCP configuration
3) Clone this repository by running  
   ```git clone https://github.com/GoogleCloudPlatform/ai-ml-recipes.git```
4) Install requirements by running ```pip install -r requirements.txt```
5) For the **PySpark notebooks**, use one of the approaches using the *Dataproc Jupyter Plugin*:
    - 5.1) [*PySpark Serverless Runtime on Google Cloud*] Create a *[Runtime Template](https://cloud.google.com/dataproc-serverless/docs/guides/create-serverless-sessions-templates)* with your desired runtime config, and use it to run your PySpark notebooks.
        - Do not forget to ensure the correct network [configuration](https://cloud.google.com/dataproc-serverless/docs/concepts/network) 
    - 5.2) [*Local runtime*] Use your local PySpark runtime
6) For the **Bigframes notebooks**, you do not need PySpark, just any kernel/environment, and the processing will leverage BigQuery in your GCP project


#### BigQuery Jupyter Plugin

We recommend leveraging the [BigQuery Jupyter Plugin](https://github.com/GoogleCloudDataproc/dataproc-jupyter-plugin), which will be available in your local environment just by installing the dependency running ```pip install -r requirements.txt```. This will enable you to:

- Connect your Jupyterlab notebooks from anywhere to Dataproc
- Develop in Python, SQL, Java/Scala, and R
- Manage Dataproc clusters and jobs
- Run notebooks in your favorite IDE that supports Jupyter using Dataproc as kernel
- Deploy a notebook as a recurring job
- View cloud and spark logs inside Jupyterlab
- View your BigQuery datasets schema inside Jupyterlab
- Manage your files on Google Cloud Storage (GCS)

## Contributing
See the contributing [instructions](./CONTRIBUTING.md) to get started contributing.

## License
All solutions within this repository are provided under the [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) license. Please see the [LICENSE](/LICENSE) file for more detailed terms and conditions.

## Disclaimer
This repository and its contents are not an official Google Product.

## Contact
Questions, issues, and comments can be raised via Github issues.
