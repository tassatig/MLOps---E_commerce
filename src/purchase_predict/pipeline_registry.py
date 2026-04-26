"""Project pipelines."""

from __future__ import annotations

# from kedro.framework.project import find_pipelines
from kedro.pipeline import Pipeline
from purchase_predict.pipelines import processing, training, loading, deployment


def register_pipelines() -> dict[str, Pipeline]:
    processing_pipeline = processing.create_pipeline()
    training_pipeline = training.create_pipeline()
    loading_pipeline = loading.create_pipeline()
    deployment_pipeline = deployment.create_pipeline()
    return {
        "processing": processing_pipeline,
        "training": training_pipeline,
        "loading": loading_pipeline,
        "deployment": deployment_pipeline,
        "__default__": loading_pipeline + processing_pipeline + training_pipeline + deployment_pipeline,
    }
