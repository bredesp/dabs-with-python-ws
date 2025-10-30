from databricks.bundles.pipelines import NotebookLibrary, Pipeline, PipelineLibrary

bsp_project_pipeline = Pipeline(
    name="bsp_project_pipeline",
    catalog="knowit_dabs_python_ws",
    target="knowit_dabs_python_ws",
    libraries=[
        PipelineLibrary(
            notebook=NotebookLibrary(path="src/dlt_pipeline.ipynb"),
        )
    ],
    configuration={
        "bundle.sourcePath": "${workspace.file_path}/src",
    },
)